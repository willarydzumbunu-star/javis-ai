from brain.intelligence import JarvisBrain
from voice.listen import listen
from voice.speak import speak

def start_jarvis():
    print("==============================")
    print("       JARVIS AI ONLINE")
    print("==============================")

    speak("Hello sir. JARVIS is online.")

    brain = JarvisBrain()

    while True:
        command = listen()

        if not command:
            continue

        if command.lower() in ["exit", "quit", "goodbye"]:
            speak("Goodbye sir. Signing off.")
            break

        try:
            answer = brain.think(command)
            print("JARVIS:", answer)
            speak(answer)

        except Exception as error:
            print("JARVIS error:", error)
            speak("I encountered a problem. Please try again.")

if __name__ == "__main__":
    start_jarvis()
