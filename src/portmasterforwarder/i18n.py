"""portmasterforwarder.i18n - menu translations.

The source strings in the code are English. Other languages live in ``locales/<code>.json`` as {"English text": "translation"}.
Anything without a translation is shown in English, so a missing entry can never break a screen.
Strings with placeholders are translated BEFORE the ``%`` is applied:  ``tr("Saved %d games") % n``.
Technical log lines written by core.py are deliberately not translated.
"""
import json
import os
from pathlib import Path

DEFAULT_LANGUAGE = "en"
LANGUAGES = [("en", "English"), ("pt-BR", "Português (Brasil)")]   # (code, name shown in the language picker)
_ALIASES = {"en": "en", "en-us": "en", "en-gb": "en", "pt": "pt-BR", "pt-br": "pt-BR", "pt_br": "pt-BR", "ptbr": "pt-BR"}

_lang = None
_tables = {}


def normalize(code):
    """'pt_BR' / 'pt' / 'PT-br' -> 'pt-BR'; anything unknown -> 'en'."""
    return _ALIASES.get(str(code or "").strip().lower(), DEFAULT_LANGUAGE)


def language_name(code):
    for c, name in LANGUAGES:
        if c == normalize(code):
            return name
    return dict(LANGUAGES)[DEFAULT_LANGUAGE]


def language_code(name):
    """'Português (Brasil)' -> 'pt-BR' (also accepts a code)."""
    for c, n in LANGUAGES:
        if name in (n, c):
            return c
    return DEFAULT_LANGUAGE


def set_language(code):
    global _lang
    _lang = normalize(code)
    return _lang


def get_language():
    """The language in use. First call: PMF_LANG, else the saved setting (config['language']), else English."""
    global _lang
    if _lang is None:
        code = os.environ.get("PMF_LANG")
        if not code:
            try:
                from . import core
                code = core.load_config(core.config_path()).get("language")
            except Exception:
                code = None
        _lang = normalize(code)
    return _lang


def locales_dir():
    return Path(__file__).resolve().parent / "locales"


def load_table(code):
    code = normalize(code)
    if code == DEFAULT_LANGUAGE:
        return {}
    if code not in _tables:
        try:
            data = json.loads((locales_dir() / ("%s.json" % code)).read_text(encoding="utf-8"))
            _tables[code] = {k: v for k, v in data.items() if isinstance(k, str) and isinstance(v, str) and v}
        except (OSError, ValueError):
            _tables[code] = {}
    return _tables[code]


def tr(text):
    """Translate an English source string (English is returned unchanged when there is no translation)."""
    if not text or not isinstance(text, str):
        return text
    lang = get_language()
    if lang == DEFAULT_LANGUAGE:
        return text
    return load_table(lang).get(text, text)
