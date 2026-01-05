import os
from Speak import speak

def openapp(command):
    if "chrome" in command:
        speak("opening chrome")
        os.startfile(r"C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Google Chrome.lnk")
    elif "vscode" or "vs code" in command:
        speak("opening vs code")
        os.startfile(r"C:\Users\HP\AppData\Local\Programs\Microsoft VS Code\Code.exe")