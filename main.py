from datetime import datetime

class Jarvis:
    def __init__(self):
        self.name = "JARVIS"
        print("\n================================")
        print("       J.A.R.V.I.S AI")
        print("================================")
        print("Systems online.")
        print("Hello, sir. How may I assist you?")
        print("Type 'help' to see my abilities.\n")

    def respond(self, command):
        command = command.lower().strip()

        if command in ["hello", "hi", "hey"]:
            return "Hello sir. Good to see you."

        elif "time" in command:
            return "The current time is " + datetime.now().strftime("%H:%M")

        elif "date" in command:
            return "Today is " + datetime.now().strftime("%A, %d %B %Y")

        elif "your name" in command:
            return "I am JARVIS, your personal AI assistant."

        elif command == "help":
            return """
My current abilities:
1. Greetings
2. Tell the time
3. Tell the date
4. Introduce myself
5. End conversation
More features coming soon!
"""

        elif command in ["exit", "quit", "shutdown"]:
            return "Goodbye sir. JARVIS signing off."

        else:
            return "I don't have that ability yet, sir."

    def start(self):
        while True:
            command = input("YOU: ")

            answer = self.respond(command)
            print("\nJARVIS:", answer, "\n")

            if command.lower().strip() in [
                "exit", "quit", "shutdown"
            ]:
                break


if __name__ == "__main__":
    assistant = Jarvis()
    assistant.start()
