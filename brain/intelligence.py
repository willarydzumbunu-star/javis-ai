
import os
from openai import OpenAI

class JarvisBrain:
    def __init__(self):
        self.client = OpenAI(
            api_key=os.getenv("OPENAI_API_KEY")
        )

    def think(self, question):
        response = self.client.responses.create(
            model="gpt-4.1-mini",
            instructions=(
                "You are JARVIS, a helpful personal AI "
                "assistant inspired by Iron Man. "
                "Be intelligent, polite and concise."
            ),
            input=question
        )

        return response.output_text
