
import subprocess

class AndroidControl:

    def __init__(self):
        pass

    def run_adb(self, command):
        try:
            result = subprocess.run(
                ["adb"] + command,
                capture_output=True,
                text=True,
                timeout=15
            )

            if result.returncode != 0:
                return result.stderr.strip()

            return result.stdout.strip()

        except FileNotFoundError:
            return "ADB is not installed."

        except subprocess.TimeoutExpired:
            return "Phone connection timed out."

    def list_devices(self):
        return self.run_adb(["devices"])

    def get_battery(self):
        return self.run_adb([
            "shell", "dumpsys", "battery"
        ])

    def get_model(self):
        return self.run_adb([
            "shell", "getprop", "ro.product.model"
        ])

    def get_android_version(self):
        return self.run_adb([
            "shell", "getprop", "ro.build.version.release"
        ])
