import subprocess
import webbrowser
import platform

def open_website(url):
    webbrowser.open(url)
    return "Opening website."

def open_application(app):
    system = platform.system()

    try:
        if system == "Windows":
            subprocess.Popen(["cmd", "/c", "start", "", app], shell=False)

        elif system == "Linux":
            subprocess.Popen([app])

        elif system == "Darwin":
            subprocess.Popen(["open", "-a", app])

        return "Opening " + app

    except Exception as error:
        return "Could not open application: " + str(error)
