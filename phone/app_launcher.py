
import subprocess

class AndroidAppLauncher:

    APPS = {
        "youtube": "com.google.android.youtube",
        "chrome": "com.android.chrome",
        "settings": "com.android.settings",
        "gmail": "com.google.android.gm",
        "maps": "com.google.android.apps.maps"
    }

    def open_app(self, app_name):
        app_name = app_name.lower().strip()

        if app_name not in self.APPS:
            return "That application is not approved."

        package = self.APPS[app_name]

        try:
            result = subprocess.run(
                [
                    "adb",
                    "shell",
                    "monkey",
                    "-p",
                    package,
                    "1"
                ],
                capture_output=True,
                text=True,
                timeout=15
            )

            if result.returncode == 0:
                return "Opening " + app_name + " on your phone."

            return "Unable to open " + app_name

        except FileNotFoundError:
            return "ADB is not installed."

        except subprocess.TimeoutExpired:
            return "Phone connection timed out."
