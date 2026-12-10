import pyautogui


def main() -> None:
    print("[1] Start bot")
    print("[2] Record actions")
    mode = input("> ")

    match mode:
        case "1":  # Run bot
            ...  # TODO
        case "2":  # Record actions
            ...  # TODO
        case _:
            raise ValueError(f"Option not allowed: {mode}")


if __name__ == "__main__":
    main()
