class JarvisSecurity:

    def __init__(self):
        self.protected_actions = [
            "delete",
            "shutdown",
            "restart",
            "send message",
            "make payment",
            "install software"
        ]

    def requires_approval(self, command):
        command = command.lower()

        for action in self.protected_actions:
            if action in command:
                return True

        return False

    def approve(self, command):
        if self.requires_approval(command):
            answer = input(
                "JARVIS: Sir, do you approve this action? (yes/no): "
            )

            return answer.lower().strip() == "yes"

        return True
