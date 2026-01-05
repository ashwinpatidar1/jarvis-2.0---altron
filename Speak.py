import pyttsx3
import threading

_lock = threading.Lock()

def speak(text: str):
    with _lock:
        engine = pyttsx3.init()
        engine.setProperty("rate", 170)
        engine.say(text)
        engine.runAndWait()
        engine.stop()
