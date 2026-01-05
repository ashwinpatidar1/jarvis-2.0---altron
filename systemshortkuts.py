
import subprocess
import ctypes


def set_brightness(level):  # level: 0–100
    subprocess.run([
        "powershell",
        "(Get-WmiObject -Namespace root/WMI -Class WmiMonitorBrightnessMethods).WmiSetBrightness(1," + str(level) + ")"
    ])
def get_current_brightness():
    result = subprocess.run(
        [
            "powershell",
            "(Get-WmiObject -Namespace root/WMI -Class WmiMonitorBrightness).CurrentBrightness"
        ],
        capture_output=True,
        text=True
    )
    return int(result.stdout.strip())


def increase_brightness(step=10):
    current = get_current_brightness()
    set_brightness(current + step)


def decrease_brightness(step=10):
    current = get_current_brightness()
    set_brightness(current - step)



VK_VOLUME_MUTE = 0xAD
VK_VOLUME_DOWN = 0xAE
VK_VOLUME_UP = 0xAF

def volume_up():
    ctypes.windll.user32.keybd_event(VK_VOLUME_UP, 0, 0, 0)

def volume_down():
    ctypes.windll.user32.keybd_event(VK_VOLUME_DOWN, 0, 0, 0)

def volume_mute():
    ctypes.windll.user32.keybd_event(VK_VOLUME_MUTE, 0, 0, 0)

def volume_up_steps(steps=5):
    for _ in range(steps):
        volume_up()

def volume_down_steps(steps=5):
    for _ in range(steps):
        volume_down()


def system_adjust(command):
    command  = command.lower()
    if "brightness" in command:
        if "increase" in command:
            increase_brightness()
        elif "full" in command:
            set_brightness(100)
        else:
            decrease_brightness()
    if "volume" in command:
        if "increase" in command:
            volume_up_steps()
        elif "decrease" in command:
            volume_down_steps()
    elif "mute" in command:
            volume_mute()


if __name__ == "__main__":
    system_adjust("volume increase")