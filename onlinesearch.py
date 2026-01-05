import webbrowser
import pyautogui
from time import sleep
from Speak import speak


#-----------------------
#  execution functions
#-----------------------

def google(query):
    if "google" in query:
        query = query.replace("google", "").strip()
    webbrowser.open(f"https://www.google.com/search?q={query}")
    speak(f"Searching {query} on Google")

def youtube(query):
    if "youtube" in query:
        query = query.replace("youtube", "").strip()
        query = query.replace("play", "").strip()
    webbrowser.open(f"https://www.youtube.com/results?search_query={query}")
    speak(f"Searching {query} on YouTube")
    pyautogui.moveTo(350, 500, duration=1)
    sleep(2)
    pyautogui.click()
    speak(f"Searching {query} on YouTube")


command_map = {
    "google" : google,
    "youtube" : youtube,
}


def webs(co):
    if "search" or "play" in co:
        co = co.replace("search", "").strip()
        co = co.replace("on", "").strip()
        print("search")

    for keyword , command in command_map.items():
        if keyword in co:
            command(co)
            return

if __name__ == "__main__":
    webs("search tera naam on google")