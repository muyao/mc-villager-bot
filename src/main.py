import pyautogui
import time

import config


time.sleep(3)  # TODO


def main() -> None:
    successfull = False

    while not successfull:
        # 1. Break lectern
        pyautogui.press(config.CONTROLS["hotkey_axe"])
        pyautogui.mouseDown(button=config.CONTROLS["attack_destroy"])
        time.sleep(config.DELAYS["lectern_break"])
        pyautogui.mouseUp(button=config.CONTROLS["attack_destroy"])
        time.sleep(config.DELAYS["item_pickup"])

        # 2. Place lectern
        pyautogui.press(config.CONTROLS["hotkey_lectern"])
        pyautogui.click(button=config.CONTROLS["use_item_place_block"])

        successfull = True  # TODO


if __name__ == "__main__":
    main()
