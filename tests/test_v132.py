"""Tests for the 1.3.2 features: ports-list import, ports image picker, ArkOS theme icons, i18n, profile detection, release zips."""
import json
import re
import shutil
import subprocess
import unittest
import zipfile
from pathlib import Path
from unittest import mock

from test_portmasterforwarder import Base, ROOT, png_bytes, pm, core   # noqa: F401  (Base builds a temporary SD card)

from portmasterforwarder import i18n   # noqa: E402

FULL_ENTRY = """<?xml version="1.0"?>
<gameList>
 <game><path>./Obscure Game.sh</path><name>Obscure Game</name><desc>You drive a tiny cart through caves and dodge falling rocks.</desc>
 <rating>0.7</rating><releasedate>20190403T000000</releasedate><developer>Cave Devs</developer><publisher>Cave Pub</publisher>
 <genre>%s</genre><image>./images/obscure.png</image><thumbnail>./images/obscure-thumb.png</thumbnail></game>
</gameList>
"""


class PortsBase(Base):
    def ports_dir(self):
        return self.share / "roms" / "ports"

    def write_ports_list(self, xml):
        (self.ports_dir() / "gamelist.xml").write_text(xml, encoding="utf-8")

    def ports_image(self, rel, data=None):
        p = self.ports_dir() / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data or png_bytes(64, 64))
        return p

    def count_net(self):
        calls = []
        orig = core.http_get

        def spy(url, *a, **k):
            calls.append(url)
            return orig(url, *a, **k)
        core.http_get = spy
        return calls


class ImportFromPortsTests(PortsBase):
    def test_import_fills_missing_fields_and_copies_images_without_internet(self):
        self.port("Obscure Game.sh")
        self.ports_image("images/obscure.png")
        self.ports_image("images/obscure-thumb.png")
        self.write_ports_list(FULL_ENTRY % pm.PLATFORMER)
        self.game("Obscure Game.sh", "portpc", shot_mode="auto")
        calls = self.count_net()
        core.apply_game(self.cfg, "Obscure Game.sh", self.log)
        e = self.entry("portpc", "Obscure Game.sh")
        self.assertEqual(e["name"], "Obscure Game")
        self.assertEqual(e["genre"], pm.PLATFORMER)
        self.assertEqual(e["developer"], "Cave Devs")
        self.assertEqual(e["publisher"], "Cave Pub")
        self.assertEqual(e["releasedate"], "20190403T000000")
        self.assertEqual(e["rating"], "0.70")
        self.assertIn("caves", e["desc"])
        self.assertEqual(e["image"], "./images/Obscure Game-image.png")
        self.assertTrue((self.share / "roms" / "portpc" / "images" / "Obscure Game-image.png").is_file())
        self.assertTrue((self.share / "roms" / "portpc" / "images" / "Obscure Game-thumbnail.png").is_file())
        self.assertEqual(calls, [], "nothing is missing, so the internet must not be used")

    def test_only_what_is_still_missing_goes_online(self):
        self.port("Celeste.sh")
        self.write_ports_list('<gameList><game><path>./Celeste.sh</path><name>Celeste</name><developer>My Own Dev</developer></game></gameList>')
        self.game("Celeste.sh", "portpc", shot_mode="auto")
        core.apply_game(self.cfg, "Celeste.sh", self.log)
        e = self.entry("portpc", "Celeste.sh")
        self.assertEqual(e["developer"], "My Own Dev")          # imported, not overwritten by Steam's value
        self.assertEqual(e["releasedate"], "20180125T000000")   # missing in the ports list -> fetched online

    def test_existing_image_is_never_replaced(self):
        self.port("Obscure Game.sh")
        self.ports_image("images/obscure.png", png_bytes(10, 10))
        self.write_ports_list(FULL_ENTRY % pm.PLATFORMER)
        imgdir = self.share / "roms" / "portpc" / "images"
        imgdir.mkdir(parents=True)
        mine = imgdir / "mine.jpg"
        mine.write_bytes(b"MY OWN PICTURE")
        (self.share / "roms" / "portpc" / "gamelist.xml").write_text(
            '<gameList><game><path>./Obscure Game.sh</path><name>Obscure Game</name><image>./images/mine.jpg</image></game></gameList>')
        self.game("Obscure Game.sh", "portpc", shot_mode="auto")
        core.apply_game(self.cfg, "Obscure Game.sh", self.log)
        self.assertEqual(self.entry("portpc", "Obscure Game.sh")["image"], "./images/mine.jpg")
        self.assertEqual(mine.read_bytes(), b"MY OWN PICTURE")

    def test_different_file_with_the_target_name_is_not_overwritten(self):
        self.ports_image("images/obscure.png", png_bytes(10, 10))
        self.write_ports_list(FULL_ENTRY % pm.PLATFORMER)
        imgdir = self.share / "roms" / "portpc" / "images"
        imgdir.mkdir(parents=True)
        (imgdir / "Obscure Game-image.png").write_bytes(b"SOMETHING ELSE")
        self.port("Obscure Game.sh")
        self.game("Obscure Game.sh", "portpc", shot_mode="auto")
        core.apply_game(self.cfg, "Obscure Game.sh", self.log)
        self.assertEqual((imgdir / "Obscure Game-image.png").read_bytes(), b"SOMETHING ELSE")
        self.assertEqual(self.entry("portpc", "Obscure Game.sh")["image"], "./images/Obscure Game-image-ports.png")

    def test_replace_keep_and_pinned_do_not_import(self):
        self.write_ports_list(FULL_ENTRY % pm.PLATFORMER)
        self.ports_image("images/obscure.png")
        self.port("Obscure Game.sh")
        for mode in ("replace", "keep"):
            shutil.rmtree(self.share / "roms" / "portpc", ignore_errors=True)
            self.game("Obscure Game.sh", "portpc", shot_mode="auto", meta_mode=mode)
            core.apply_game(self.cfg, "Obscure Game.sh", self.log)
            e = self.entry("portpc", "Obscure Game.sh") or {}
            self.assertNotEqual(e.get("developer"), "Cave Devs", mode)
            self.assertFalse((self.share / "roms" / "portpc" / "images" / "Obscure Game-image.png").exists(), mode)
        shutil.rmtree(self.share / "roms" / "portpc", ignore_errors=True)
        self.game("Obscure Game.sh", "portpc", shot_mode="auto", manual={"developer": "Pinned Dev"})
        core.apply_game(self.cfg, "Obscure Game.sh", self.log)
        self.assertEqual(self.entry("portpc", "Obscure Game.sh")["developer"], "Pinned Dev")

    def test_switch_off_and_junk_values(self):
        self.write_ports_list((FULL_ENTRY % "Totally Made Up Genre").replace("<rating>0.7</rating>", "<rating>0</rating>"))
        self.port("Obscure Game.sh")
        self.game("Obscure Game.sh", "portpc", shot_mode="none")
        core.apply_game(self.cfg, "Obscure Game.sh", self.log)
        e = self.entry("portpc", "Obscure Game.sh")
        self.assertNotEqual(e.get("genre"), "Totally Made Up Genre")   # only the 15 standard genres
        self.assertIn(e.get("genre"), (None, "") + tuple(pm.GENRES))
        self.assertNotEqual(e.get("rating"), "0.00")                   # 0 = not rated
        self.assertNotIn("image", e)                                   # image mode "none"
        shutil.rmtree(self.share / "roms" / "portpc")
        self.cfg["import_ports"] = False
        core.apply_game(self.cfg, "Obscure Game.sh", self.log)
        self.assertNotEqual((self.entry("portpc", "Obscure Game.sh") or {}).get("developer"), "Cave Devs")

    def test_ports_folder_is_never_modified(self):
        self.write_ports_list(FULL_ENTRY % pm.PLATFORMER)
        self.ports_image("images/obscure.png")
        self.port("Obscure Game.sh")
        before = {p: p.read_bytes() for p in self.ports_dir().rglob("*") if p.is_file()}
        self.game("Obscure Game.sh", "portpc", shot_mode="auto")
        core.apply_game(self.cfg, "Obscure Game.sh", self.log)
        after = {p: p.read_bytes() for p in self.ports_dir().rglob("*") if p.is_file()}
        self.assertEqual(before, after)


class PortsImagePickerTests(PortsBase):
    def test_candidates_come_from_the_usual_folders_best_match_first(self):
        for rel in ("Celeste Logo.png", "images/Celeste-image.png", "media/images/Stardew Valley.png", "downloaded_images/celeste_box.jpg",
                    "images/Hades.png", "notes.txt"):
            self.ports_image(rel)
        names = [p.name for p in core.ports_image_candidates(self.cfg, "Celeste.sh")]
        self.assertNotIn("notes.txt", names)
        self.assertEqual(len(names), 5)
        self.assertEqual(set(names[:3]), {"Celeste Logo.png", "Celeste-image.png", "celeste_box.jpg"})
        self.assertIn(names[-1], ("Hades.png", "Stardew Valley.png"))

    def test_the_picture_the_ports_list_uses_comes_first(self):
        self.ports_image("images/Celeste-image.png")
        self.ports_image("images/zzz.png")
        self.write_ports_list('<gameList><game><path>./Celeste.sh</path><image>./images/zzz.png</image></game></gameList>')
        self.assertEqual(core.ports_image_candidates(self.cfg, "Celeste.sh")[0].name, "zzz.png")

    def test_choosing_saves_local_mode_and_apply_uses_it(self):
        pic = self.ports_image("images/chosen.png", png_bytes(200, 100))
        self.port("Celeste.sh")
        self.game("Celeste.sh", "portpc")
        up = core.choose_local_image(self.cfg, "Celeste.sh", pic)
        self.assertEqual(up, {"shot_mode": "local", "shot_local": str(pic)})
        self.assertEqual(self.cfg["games"]["Celeste.sh"]["shot_mode"], "local")
        core.apply_game(self.cfg, "Celeste.sh", self.log)
        imgs = list((self.share / "roms" / "portpc" / "images").glob("Celeste-image.*"))
        self.assertEqual(len(imgs), 1)

    def test_no_ports_folder_or_pictures_gives_empty_list(self):
        self.assertEqual(core.ports_image_candidates(self.cfg, "Celeste.sh"), [])
        self.assertEqual(core.ports_image_candidates({"share": str(self.tmp / "nope")}, "x.sh"), [])


class ThemeIconTests(unittest.TestCase):
    """The ArkOS Art Book Next port keeps <key>.svg (logo) + <key>.png (art) directly in _inc/systems."""

    def setUp(self):
        import tempfile
        self.tmp = Path(tempfile.mkdtemp())
        t = self.tmp / "themes" / "es-theme-art-book-next-arkos-main" / "_inc" / "systems"
        t.mkdir(parents=True)
        for k in ("gba", "snes", "nes", "ports", "pc", "gc", "ps2", "wii", "xbox"):
            (t / (k + ".svg")).write_text("<svg/>")
            (t / (k + ".png")).write_bytes(b"x")
        (t / "steam.png").write_bytes(b"x")            # artwork only: no logo
        (t / "android.png").write_bytes(b"x")
        (self.tmp / "es_settings.cfg").write_text('<string name="ThemeSet" value="es-theme-art-book-next-arkos-main" />')
        self._o = (core.ES_SETTINGS_FILE, core.THEME_BASE_DIRS)
        core.ES_SETTINGS_FILE = str(self.tmp / "es_settings.cfg")
        core.THEME_BASE_DIRS = (str(self.tmp / "themes"),)
        self.cfg = {"profile": "arkos"}

    def tearDown(self):
        core.ES_SETTINGS_FILE, core.THEME_BASE_DIRS = self._o
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_pc_uses_an_icon_that_has_a_logo(self):
        for k in ("steam", "windows", "pc"):
            self.assertEqual(core.resolve_theme(self.cfg, k), "pc")

    def test_android_keeps_its_own_artwork(self):
        self.assertEqual(core.resolve_theme(self.cfg, "android"), "android")

    def test_unknown_key_falls_back_to_ports_and_known_ones_stay(self):
        self.assertEqual(core.resolve_theme(self.cfg, "gc"), "gc")
        self.assertEqual(core.resolve_theme(self.cfg, "nosuchsystem"), "ports")

    def test_knulli_is_untouched(self):
        self.assertEqual(core.resolve_theme({"profile": "knulli"}, "steam"), "steam")
        self.assertEqual(core.friendly_themes({"profile": "knulli"}), list(core.FRIENDLY_THEMES))

    def test_icon_list_only_offers_icons_the_theme_has(self):
        keys = [k for _t, k in core.friendly_themes(self.cfg)]
        self.assertIn("pc", keys)
        self.assertIn("android", keys)
        self.assertIn("gc", keys)
        self.assertEqual(keys.count("pc"), 1)
        self.assertNotIn("steam", keys)
        self.assertNotIn("switch", keys)          # not in this (fake) theme
        self.assertIn("ports", keys)

    def test_unreadable_theme_keeps_the_chosen_icon(self):
        core.THEME_BASE_DIRS = (str(self.tmp / "nowhere"),)
        self.assertEqual(core.resolve_theme(self.cfg, "steam"), "steam")

    def test_system_block_written_for_arkos_uses_the_resolved_icon(self):
        es = self.tmp / "es_systems.cfg"
        es.write_text("<systemList>\n</systemList>\n")
        share = self.tmp / "card"
        (share / "ports").mkdir(parents=True)
        cfg = core.load_config(self.tmp / "c.json")
        cfg.update(profile="arkos", share=str(share), ports_dir=str(share / "ports"), roms_dir=str(share))
        with mock.patch.dict(core.PROFILES["arkos"], {"es_file": str(es)}):
            core.install_systems(cfg, False, lambda m: None)
        self.assertIn("<theme>pc</theme>", es.read_text())
        self.assertNotIn("<theme>steam</theme>", es.read_text())


class ProfileTests(unittest.TestCase):
    def test_both_profiles_exist_and_knulli_is_the_default_when_unknown(self):
        self.assertEqual(set(core.PROFILES), {"knulli", "arkos"})
        with mock.patch("os.path.isdir", return_value=False), mock.patch("os.path.isfile", return_value=False):
            self.assertEqual(core.detect_profile({}), "knulli")
        self.assertEqual(core.load_config(Path("/nonexistent/c.json"))["profile"], "auto")

    def test_detects_on_the_handheld(self):
        with mock.patch("os.path.isdir", side_effect=lambda p: p == "/userdata/roms"):
            self.assertEqual(core.detect_profile({}), "knulli")
        with mock.patch("os.path.isdir", return_value=False), \
                mock.patch("os.path.isfile", side_effect=lambda p: p == "/etc/emulationstation/es_systems.cfg"), \
                mock.patch("sys.platform", "linux"):
            self.assertEqual(core.detect_profile({}), "arkos")

    def test_detects_from_the_card_layout_on_a_desktop(self):
        import tempfile
        tmp = Path(tempfile.mkdtemp())
        try:
            (tmp / "k" / "roms" / "ports").mkdir(parents=True)
            (tmp / "a" / "ports").mkdir(parents=True)
            with mock.patch("sys.platform", "win32"):
                self.assertEqual(core.detect_profile({"share": str(tmp / "k")}), "knulli")
                self.assertEqual(core.detect_profile({"share": str(tmp / "a")}), "arkos")
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def test_explicit_choice_wins(self):
        self.assertEqual(core.profile_key({"profile": "arkos"}), "arkos")
        self.assertEqual(core.profile_key({"profile": "knulli"}), "knulli")

    def test_notice_says_knulli_only_and_darkos_experimental(self):
        self.assertIn("tested on Knulli only", core.COMPAT_NOTICE)
        self.assertIn("dArkOS", core.COMPAT_NOTICE)
        self.assertIn("experimental", core.COMPAT_NOTICE)

    def test_arkos_layout_on_a_desktop_card(self):
        cfg = {"profile": "arkos", "share": "/card"}
        with mock.patch("sys.platform", "win32"):
            self.assertEqual(core.get_path(cfg, "ports_dir"), Path("/card") / "ports")


class I18nTests(unittest.TestCase):
    def tearDown(self):
        i18n.set_language("en")

    def used_strings(self):
        import ast
        found = {}
        for f in ("app.py", "padgui.py"):
            tree = ast.parse((ROOT / "src" / "portmasterforwarder" / f).read_text(encoding="utf-8"))
            for n in ast.walk(tree):
                if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "tr" and n.args \
                        and isinstance(n.args[0], ast.Constant) and isinstance(n.args[0].value, str):
                    found[n.args[0].value] = f
        return found

    def table(self):
        return json.loads((ROOT / "src" / "portmasterforwarder" / "locales" / "pt-BR.json").read_text(encoding="utf-8"))

    def test_english_is_returned_unchanged_and_unknown_text_falls_back(self):
        i18n.set_language("en")
        self.assertEqual(i18n.tr("Options"), "Options")
        i18n.set_language("pt-BR")
        self.assertEqual(i18n.tr("Options"), "Opções")
        self.assertEqual(i18n.tr("A string nobody translated"), "A string nobody translated")
        self.assertEqual(i18n.tr(""), "")

    def test_language_codes_are_normalized(self):
        self.assertEqual(i18n.normalize("pt_BR"), "pt-BR")
        self.assertEqual(i18n.normalize("PT"), "pt-BR")
        self.assertEqual(i18n.normalize("xx"), "en")
        self.assertEqual(i18n.language_code("Português (Brasil)"), "pt-BR")
        self.assertEqual(i18n.language_name("pt-BR"), "Português (Brasil)")

    def test_missing_or_broken_locale_file_does_not_break(self):
        i18n._tables.pop("pt-BR", None)
        with mock.patch.object(i18n, "locales_dir", return_value=Path("/nonexistent")):
            i18n.set_language("pt-BR")
            self.assertEqual(i18n.tr("Options"), "Options")
        i18n._tables.pop("pt-BR", None)

    def test_dynamic_strings_are_translated_before_the_percent(self):
        i18n.set_language("pt-BR")
        self.assertEqual(i18n.tr("Rating: %s / 10") % "8", "Nota: 8 / 10")

    def test_every_menu_string_has_a_translation_and_none_is_stale(self):
        used, table = self.used_strings(), self.table()
        same_in_both = {"Steam", "Wikipedia", "RAWG", "Google", "Menu"}
        missing = [s for s in used if s not in table and s not in same_in_both]
        self.assertEqual(missing, [])
        self.assertEqual([k for k in table if k not in used], [])

    def test_placeholders_match(self):
        for k, v in self.table().items():
            self.assertEqual(sorted(re.findall(r"%[sd]", k)), sorted(re.findall(r"%[sd]", v)), k)

    def test_translation_files_are_utf8_json_of_strings(self):
        for p in (ROOT / "src" / "portmasterforwarder" / "locales").glob("*.json"):
            data = json.loads(p.read_text(encoding="utf-8"))
            self.assertTrue(all(isinstance(k, str) and isinstance(v, str) for k, v in data.items()), p.name)

    def test_config_stores_the_language(self):
        self.assertEqual(core.load_config(Path("/nonexistent/c.json"))["language"], "en")


class ReleaseBuildTests(unittest.TestCase):
    def test_build_script_makes_both_zips_with_checksums(self):
        if shutil.which("bash") is None:
            self.skipTest("bash not available")
        import tempfile
        out = Path(tempfile.mkdtemp())
        try:
            r = subprocess.run(["bash", str(ROOT / "scripts" / "build_release.sh"), str(out)], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            from portmasterforwarder import __version__ as ver
            kn = out / ("PortMasterForwarder-%s-knulli.zip" % ver)
            dk = out / ("PortMasterForwarder-%s-darkos.zip" % ver)
            for z in (kn, dk):
                self.assertTrue(z.is_file(), z)
                self.assertTrue(Path(str(z) + ".sha256").is_file())
            kn_names = zipfile.ZipFile(kn).namelist()
            dk_names = zipfile.ZipFile(dk).namelist()
            self.assertIn("roms/tools/PortMasterForwarder.sh", kn_names)
            self.assertTrue(any(n.startswith("roms/tools/PortMasterForwarder/portmasterforwarder/locales/") for n in kn_names))
            self.assertIn("PortMasterForwarder.sh", dk_names)
            self.assertIn("README.txt", dk_names)
            self.assertTrue(any(n.startswith("PortMasterForwarder/portmasterforwarder/locales/pt-BR.json") for n in dk_names))
            self.assertFalse(any("__pycache__" in n for n in kn_names + dk_names))
            # both zips carry the same unified core and the version
            for z in (kn, dk):
                core_name = [n for n in zipfile.ZipFile(z).namelist() if n.endswith("portmasterforwarder/__init__.py")][0]
                self.assertIn('"%s"' % ver, zipfile.ZipFile(z).read(core_name).decode())
            self.assertNotIn(b"DarkosRE / DarkOS (ArkOS family)\"", zipfile.ZipFile(dk).read(
                [n for n in dk_names if n.endswith("portmasterforwarder/core.py")][0]).split(b"COMPAT_NOTICE")[0][-200:])
        finally:
            shutil.rmtree(out, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
