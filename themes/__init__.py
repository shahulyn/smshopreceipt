from .eid_lantern import THEME as EID_LANTERN
from .ramadan_dark import THEME as RAMADAN_DARK
from .festive_glass import THEME as FESTIVE_GLASS

THEMES = {
    "eid_lantern": EID_LANTERN,
    "ramadan_dark": RAMADAN_DARK,
    "festive_glass": FESTIVE_GLASS,
}


def get_theme(theme_key):
    return THEMES.get(theme_key, THEMES["eid_lantern"])


def list_themes():
    return [
        {"key": key, "name": value["name"]}
        for key, value in THEMES.items()
    ]
