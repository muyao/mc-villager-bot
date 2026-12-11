import pyautogui
import time

import config
import helpers


def main() -> None:
    print("Starting in 3 seconds")
    time.sleep(3)

    start = time.time()
    lecterns_destroyed = 0
    print("\rStarted" + " " * 16)

    while True:
        # 1. Look at lectern
        pyautogui.keyDown(config.CONTROLS["strafe_left"])
        time.sleep(config.DURATIONS["walk"])
        pyautogui.keyUp(config.CONTROLS["strafe_left"])

        # 2. Break lectern
        pyautogui.press(config.CONTROLS["hotkey_axe"])
        pyautogui.mouseDown(button=config.CONTROLS["attack_destroy"])
        time.sleep(config.DELAYS["lectern_break"])
        pyautogui.mouseUp(button=config.CONTROLS["attack_destroy"])
        time.sleep(config.DELAYS["item_pickup"])
        lecterns_destroyed += 1

        # 3. Place lectern
        pyautogui.press(config.CONTROLS["hotkey_lectern"])
        pyautogui.click(button=config.CONTROLS["use_item_place_block"])
        time.sleep(config.DELAYS["villager_get_job"])

        # 4. Interact with villager
        pyautogui.keyDown(config.CONTROLS["walk_forward"])
        time.sleep(config.DURATIONS["walk"])
        pyautogui.keyUp(config.CONTROLS["walk_forward"])
        pyautogui.click(button=config.CONTROLS["use_item_place_block"])

        # 5. Hover over enchanted book
        try:
            book_location = pyautogui.locateCenterOnScreen(
                config.PATHS["enchanted_book"],
                confidence=0.8,
            )
            book_location = helpers.retina_compat(book_location)
            pyautogui.moveTo(book_location)
        except pyautogui.ImageNotFoundException:
            # Skip enchantment checking if no enchanted book found
            pyautogui.press("escape")

            # Failsafe if villager GUI did not open
            try:
                pyautogui.locateOnScreen(
                    config.PATHS["leave"],
                    confidence=0.8,
                )
                pyautogui.press("escape")
            except pyautogui.ImageNotFoundException:
                pass
            continue

        # 6. Check enchantment
        try:
            pyautogui.locateOnScreen(
                config.PATHS["enchantment"],
                confidence=0.97,
            )
        except pyautogui.ImageNotFoundException:
            # Enchantment not wanted
            pyautogui.press("escape")
            continue

        break

    # 7. Buy book
    pyautogui.click()
    pyautogui.click(config.LOCATIONS["buy_slot"])
    pyautogui.press("escape")

    # 8. Leave
    pyautogui.press("escape")
    leave_location = pyautogui.locateCenterOnScreen(
        config.PATHS["leave"],
        confidence=0.8,
    )
    leave_location = helpers.retina_compat(leave_location)
    pyautogui.click(leave_location)

    end = time.time()
    print(
        f"Finished after {int((end - start) // 60)} minutes and "
        f"{int((end - start) % 60)} seconds"
    )
    print(f"Destroyed {lecterns_destroyed} lecterns")


if __name__ == "__main__":
    main()
