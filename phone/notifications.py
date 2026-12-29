import subprocess

class JarvisNotifications:

    def get_phone_notifications(self):
        try:
            result = subprocess.run(
                [
                    "adb",
                    "shell",
                    "dumpsys",
                    "notification"
                ],
                capture_output=True,
                text=True,
                timeout=20
            )

            if result.returncode != 0:
                return "Unable to access phone notifications."

            return result.stdout

        except FileNotFoundError:
            return "ADB is not installed."

        except subprocess.TimeoutExpired:
            return "Phone connection timed out."

    def get_status(self):
        return "Notification system ready."
