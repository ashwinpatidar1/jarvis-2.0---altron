import speech_recognition as sr
from web import execute_command
from boot_greeting import greetings
from Speak import speak


def listen():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=0.5)
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio)
        print("You said:", query)
        return query.lower()

    except sr.UnknownValueError:
        print("Could not understand audio")
        return ""

    except sr.RequestError as e:
        print(f"Recognition error: {e}")
        return ""


def execution():
    while True:
        audio = listen()
        if audio == "exit" or audio == "quit" or audio == "stop":
            return
        execute_command(audio)


if __name__ == "__main__":
    greetings()
    execution()
    speak("see you again , sir!")
