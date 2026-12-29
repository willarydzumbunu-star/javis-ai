from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.graphics import Color, RoundedRectangle


class JarvisApp(App):

    def build(self):
        root = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=15
        )

        with root.canvas.before:
            Color(0.01, 0.03, 0.09, 1)
            self.bg = RoundedRectangle(
                pos=root.pos,
                size=root.size
            )

        root.bind(
            pos=self.update_bg,
            size=self.update_bg
        )

        title = Label(
            text="[b]J.A.R.V.I.S.[/b]",
            markup=True,
            font_size="32sp",
            color=(0, 0.85, 1, 1),
            size_hint_y=0.2
        )

        subtitle = Label(
            text="YOUR PERSONAL AI ASSISTANT",
            font_size="13sp",
            color=(0.3, 0.8, 1, 1)
        )

        self.reply = Label(
            text="Good day, sir.\nI am ready to assist you.",
            font_size="18sp",
            color=(0, 0.9, 1, 1)
        )

        self.command = TextInput(
            hint_text="Enter your command...",
            multiline=False,
            size_hint_y=None,
            height=55
        )

        send = Button(
            text="SEND COMMAND",
            size_hint_y=None,
            height=55,
            background_color=(0, 0.4, 0.8, 1)
        )

        send.bind(on_press=self.execute_command)

        root.add_widget(title)
        root.add_widget(subtitle)
        root.add_widget(self.reply)
        root.add_widget(self.command)
        root.add_widget(send)

        return root

    def update_bg(self, instance, value):
        self.bg.pos = instance.pos
        self.bg.size = instance.size

    def execute_command(self, instance):
        command = self.command.text.lower().strip()

        if command == "hello":
            response = "Hello, sir. How can I help?"

        elif command == "who are you":
            response = "I am JARVIS, your personal AI assistant."

        elif command == "status":
            response = "JARVIS interface is online."

        elif command == "help":
            response = "Try: hello, who are you, or status."

        else:
            response = "I am learning that command, sir."

        self.reply.text = response
        self.command.text = ""


if __name__ == "__main__":
    JarvisApp().run()
