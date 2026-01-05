
from openapps import openapp
from onlinesearch import webs
from systemshortkuts import system_adjust
from jokes import joke
from Speak import speak
from pcfunctions import *



# =========================
# Command Handlers
# =========================
def handle_open(command: str):
    openapp(command)


def handle_search(command: str):
    speak("Searching")
    webs(command)


def handle_time(command: str):
    print("Time")
    from datetime import datetime

    speak(datetime.now().strftime("It is %I %M %p"))


def handle_system(command: str):
    system_adjust(command)


def handle_joke(command: str):
    joke1 = joke()
    print(joke1)
    speak(joke1)

def hshutdown(command):
    shutdown()

def hsleep(command):
    sleep()

def hrestart(command):
    restart()

def hlock(command):
    lock()

def hcancel(command):
    cancel()


# =========================
# Dispatcher Table
# =========================

COMMAND_MAP = {
    "open": handle_open,
    "search": handle_search,
    "time": handle_time,
    "volume": handle_system,
    "mute": handle_system,
    "brightness": handle_system,
    "joke": handle_joke,
    "jokes": handle_joke,
    "shutdown": hshutdown,
    "sleep": hsleep,
    "restart": hrestart,
    "lock": hlock,
    "cancel": hcancel,
    "cancel shutdown": hcancel
}


# =========================
# Command Executor
# =========================

def execute_command(command):
    command = command.lower().strip()
    print(f"Received: {command}")

    for keyword, handler in COMMAND_MAP.items():
        if keyword in command:
            handler(command)
            return

    speak("Command not recognized")


# =========================
# Test Entry Point
# =========================
if __name__ == "__main__":
    cmd = "lock"
    execute_command(cmd)

