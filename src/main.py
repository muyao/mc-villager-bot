import pyautogui
import time

import config
import helpers


time.sleep(3)  # TODO


def main() -> None:
    successful = False

    while not successful:
        # 1. Break lectern
        pyautogui.press(config.CONTROLS["hotkey_axe"])
        pyautogui.mouseDown(button=config.CONTROLS["attack_destroy"])
        time.sleep(config.DELAYS["lectern_break"])
        pyautogui.mouseUp(button=config.CONTROLS["attack_destroy"])
        time.sleep(config.DELAYS["item_pickup"])

        # 2. Place lectern
        pyautogui.press(config.CONTROLS["hotkey_lectern"])
        pyautogui.click(button=config.CONTROLS["use_item_place_block"])
        time.sleep(config.DELAYS["villager_get_job"])

        # 3. Interact with villager
        pyautogui.keyDown(config.CONTROLS["walk_forward"])
        time.sleep(config.DURATIONS["walk"])
        pyautogui.keyUp(config.CONTROLS["walk_forward"])
        pyautogui.click(button=config.CONTROLS["use_item_place_block"])

        # 4. Hover over enchanted book
        try:
            book_location = pyautogui.locateCenterOnScreen(
                config.PATHS["enchanted_book"],
                confidence=0.8,
            )
            book_location = helpers.retina_compat(book_location)
            pyautogui.moveTo(book_location)
        except pyautogui.ImageNotFoundException:
            continue

        successful = True  # TODO


if __name__ == "__main__":
    main()
