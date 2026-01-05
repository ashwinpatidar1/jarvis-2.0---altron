import ctypes
import subprocess
import os


def lock():
    ctypes.windll.user32.LockWorkStation()


def sleep():
    subprocess.run(
        ["rundll32.exe", "powrprof.dll,SetSuspendState", "0", "1", "0"],
        shell=True
    )


def shutdown():
    os.system("shutdown /s /t 0")


def restart():
    os.system("shutdown /r /t 0")


def cancel():
    os.system("shutdown /a")
