from brain.memory import JarvisMemory
from computer.control import open_website, open_application
from phone.app_launcher import AndroidAppLauncher
class JarvisCommands:

    def __init__(self):
        self.memory = JarvisMemory()
self.andtoid=AndroidAppLauncher()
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

        elif command == "open youtube":
            return open_website("https://youtube.com")

        elif command == "help":
            return """
JARVIS COMMANDS:

remember favourite app is Chrome
recall favourite app
forget favourite app
search Python programming
open youtube
"""

        else:
            return "Command not recognised. Try help."

