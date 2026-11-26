import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
try:
    from portmasterforwarder import padgui as g, core
except ImportError:          # pygame not installed (CI) -> skip
    g = None


@unittest.skipIf(g is None, "pygame not installed")
class NewCategoryFlow(unittest.TestCase):
    def test_x_opens_only_the_keyboard_and_creates_the_category(self):
        class App:
            def __init__(s):
                s.stack, s.toast, s.cfg = [], "", core.load_config("/nonexistent/c.json")
                s.games = []
            def push(s, x): s.stack.append(x)
            def save(s): pass
        a = App()
        ls = g.ListScreen.__new__(g.ListScreen)
        ls.app, ls.i = a, 0
        a.stack = [ls]
        ls.handle("x")
        self.assertEqual([type(x).__name__ for x in a.stack], ["ListScreen", "Keyboard"])
        a.stack[-1].t = "3DS"
        a.stack[-1].handle("start")
        nc = a.stack[-1]
        while core.FRIENDLY_THEMES[nc.i][1] != "3ds":
            nc.handle("down")
        nc.handle("accept")
        self.assertEqual(a.cfg["categories"][-1]["theme"], "3ds")
        self.assertEqual(len(a.stack), 1)


@unittest.skipIf(g is None, "pygame not installed")
class RemoveFlows(unittest.TestCase):
    def setUp(self):
        import tempfile
        self.tmp = Path(tempfile.mkdtemp())
        (self.tmp / "roms" / "ports").mkdir(parents=True)
        (self.tmp / "roms" / "ports" / "Celeste.sh").write_text("#!/bin/bash\n")
        cfg = core.load_config("/nonexistent/c.json")
        cfg["share"] = str(self.tmp)
        cfg["games"]["Celeste.sh"] = {"cat": "portpc", "steam_checked": True, "shot_mode": "none", "meta_mode": "keep"}
        core.apply_game(cfg, "Celeste.sh", lambda m: None)

        class App:
            stack, toast, games, fetched = [], "", ["Celeste.sh"], {}
            def save(s): pass
            def say(s, m): pass
        self.app = App()
        self.app.cfg = cfg
        self.ls = g.ListScreen.__new__(g.ListScreen)
        self.ls.app, self.ls.i, self.ls.top = self.app, 0, 0
        self.gs = g.GameScreen.__new__(g.GameScreen)
        self.gs.app, self.gs.name = self.app, "Celeste.sh"
        self.app.stack = [self.ls, self.gs]

    def test_game_screen_has_remove_and_delete_rows(self):
        self.assertEqual(g.GameScreen.row_tags(self.gs)[-2:], ["remove", "delete"])

    def test_remove_forwarder_keeps_the_game_and_returns_to_the_list(self):
        self.gs.do_remove(False)
        self.assertFalse((self.tmp / "roms" / "portpc" / "Celeste.sh").exists())
        self.assertTrue((self.tmp / "roms" / "ports" / "Celeste.sh").exists())
        self.assertEqual(self.app.stack, [self.ls])

    def test_delete_game_removes_everything_and_clamps_the_list(self):
        self.gs.do_delete()
        self.assertFalse((self.tmp / "roms" / "ports" / "Celeste.sh").exists())
        self.assertEqual(self.app.games, [])
        self.assertEqual((self.app.stack, self.ls.i), ([self.ls], 0))


if __name__ == "__main__":
    unittest.main()
