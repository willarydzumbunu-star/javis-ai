
from brain.memory import JarvisMemory
from computer.control import open_website
from phone.app_launcher import AndroidAppLauncher


class JarvisCommands:

    def __init__(self):
        self.memory = JarvisMemory()
        self.android = AndroidAppLauncher()

    def execute(self, command):
        command = command.lower().strip()

        if command.startswith("remember "):
            parts = command.replace("remember ", "", 1)

            if " is " in parts:
                key, value = parts.split(" is ", 1)
                return self.memory.remember(key, value)

            return "Please tell me what to remember."

        elif command.startswith("recall "):
            key = command.replace("recall ", "", 1)
            return self.memory.recall(key)

        elif command.startswith("forget "):
            key = command.replace("forget ", "", 1)
            return self.memory.forget(key)

        elif command.startswith("search "):
            query = command.replace("search ", "", 1)
            open_website(
                "https://www.google.com/search?q=" +
                query.replace(" ", "+")
            )
            return "Searching the web, sir."

        elif command.startswith("open "):
            app_name = command.replace("open ", "", 1).strip()
            return self.android.open_app(app_name)

        elif command == "help":
            return """
JARVIS COMMANDS:

remember favourite app is Chrome
recall favourite app
forget favourite app
search Python programming
open youtube
open chrome
open gmail
open maps
open settings
help
"""

        else:
            return "Command not recognised. Try help."
