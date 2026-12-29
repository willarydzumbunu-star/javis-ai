import subprocess

class AndroidControl:

    def __init__(self):
        self.device = "127.0.0.1:5555"

    def connect(self):
        result = subprocess.run(
            ["adb", "connect", self.device],
            capture_output=True,
            text=True
        )
        return result.stdout or result.stderr

    def open_app(self, package):
        return subprocess.run(
            ["adb", "shell", "monkey", "-p", package, "1"],
            capture_output=True,
            text=True
        ).stdout

    def get_battery(self):
        result = subprocess.run(
            ["adb", "shell", "dumpsys", "battery"],
            capture_output=True,
            text=True
        )
        return result.stdout
