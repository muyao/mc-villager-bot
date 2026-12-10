import pyautogui
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent

USING_RETINA = True

CONTROLS = {
    "attack_destroy": "right",
    "use_item_place_block": "left",
    "hotkey_lectern": "c",
    "hotkey_axe": "3",
    "walk_forward": "w",
    "strafe_left": "a",
}

DELAYS = {
    "lectern_break": 0.7,
    "item_pickup": 0.3,
    "villager_get_job": 1,
}

DURATIONS = {
    "walk": 0.7,
}

PATHS = {
    "enchanted_book": str(PROJECT_ROOT / "assets" / "enchanted_book.png"),
    "leave": str(PROJECT_ROOT / "assets" / "leave.png"),
    "enchantment": str(
        PROJECT_ROOT / "assets" / "enchantments" / "sweeping_edge.png"
    ),
}

LOCATIONS = {
    "buy_slot": pyautogui.Point(1986, 577),
}
