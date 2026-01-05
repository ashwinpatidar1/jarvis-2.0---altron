
import random
from Speak import speak

def greetings():
    seta = [1, 2, 3, 4]
    a = random.choice(seta)

    match a:
        case 1:
            speak("it's altron , what's wrong")

        case 2:
            speak("it's altron , what's the mission now")

        case 3:
            speak("altron is ready to smash")

        case 4:
            speak("it's altron , what to do now")

