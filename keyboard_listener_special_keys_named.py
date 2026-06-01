from pynput import keyboard

def on_press(key):

    try:
        print("Key Pressed : ", key.char)

    except AttributeError:

        if key == keyboard.Key.space:
            print("Special key pressed: SPACE")

        elif key == keyboard.Key.enter:
            print("Special key pressed: ENTER")

        elif key == keyboard.Key.tab:
            print("Special key pressed: TAB")

        elif key == keyboard.Key.shift:
            print("Special key pressed: SHIFT")

        elif key == keyboard.Key.ctrl_l:
            print("Special key pressed: LEFT CTRL")

        elif key == keyboard.Key.ctrl_r:
            print("Special key pressed: RIGHT CTRL")

        elif key == keyboard.Key.alt_l:
            print("Special key pressed: LEFT ALT")

        elif key == keyboard.Key.alt_r:
            print("Special key pressed: RIGHT ALT")

        elif key == keyboard.Key.backspace:
            print("Special key pressed: BACKSPACE")

        elif key == keyboard.Key.delete:
            print("Special key pressed: DELETE")

        elif key == keyboard.Key.esc:
            print("Special key pressed: ESC")

        else:
            print("Other special key pressed : ", key)


def on_release(key):

    if key == keyboard.Key.esc:
        print("Exiting...")
        return False


print("Press keys (ESC to quit)")

with keyboard.Listener(
        on_press=on_press,
        on_release=on_release) as listener:
    listener.join()