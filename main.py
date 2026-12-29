
from brain.intelligence import JarvisBrain
from brain.commands import JarvisCommands
from voice.listen import listen
from voice.speak import speak

def start_jarvis():
    print("JARVIS AI ONLINE")

    brain = JarvisBrain()
    commands = JarvisCommands()

    speak("Hello sir. All systems are ready.")

    while True:
        command = listen()

        if not command:
            continue

        if command.lower() in ["exit", "quit", "goodbye"]:
            speak("Goodbye sir.")
            break

        try:
            if command.lower().startswith(
                ("remember ", "recall ", "forget ",
                 "search ", "open youtube", "help")
            ):
                answer = commands.execute(command)
            else:
                answer = brain.think(command)

            print("JARVIS:", answer)
            speak(answer)

        except Exception as error:
            print("JARVIS error:", error)
            speak("I encountered a problem, sir.")

if __name__ == "__main__":
    start_jarvis()
