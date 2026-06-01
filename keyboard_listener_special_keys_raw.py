from pynput import keyboard

def on_press(key):
    try:
        print("Key Pressed : ", key)
    except AttributeError:
        print("Special Key Pressed : ", key)
    
def on_release(key):
    if key == keyboard.Key.esc:
        print("Exiting...")
        # Stop listener
        return False
    
print("Press keys (ESC to quit)")       
with keyboard.Listener(
        on_press=on_press,
        on_release=on_release) as listener:
    listener.join()

