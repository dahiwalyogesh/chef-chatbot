import os
from dotenv import load_dotenv
from anthropic import Anthropic, APIError
load_dotenv()
class ChefChatbot:
    def __init__(self, system_prompt, max_messages=10):
        self.client = Anthropic(api_key=os.getenv("L1"))
        self.system_prompt = system_prompt
        self.max_messages = max_messages
        self.messages = []

    def ask(self, user_text):
        if not user_text.strip():
            return "Please type a cooking question first!"

        self.messages.append({"role": "user", "content": user_text})

        try:
            response = self.client.messages.create(
                model="claude-haiku-4-5-20251001",
                max_tokens=1000,
                system=self.system_prompt,
                messages=self.messages,
            )
        except APIError as error:
            self.messages.pop()  # Remove the failed user message
            return f"Sorry, the kitchen is closed: {error}"

        reply = ""
        for block in response.content:
            if block.type == "text":
                reply += block.text

        self.messages.append({"role": "assistant", "content": reply})

        # Remove the oldest messages from the front until within limit
        while len(self.messages) > self.max_messages:
            self.messages.pop(0)
            self.messages.pop(0)

        return reply

    def reset(self):
        self.messages = []

def main():
    bot = ChefChatbot("You are a friendly Italian head chef. Keep answers short.", max_messages=10)
    print(" Chef Chatbot (type 'bye' to quit)")
    while True:
        user_text = input("You: ")
        if user_text.strip().lower() == "bye":
            print("Chef: Goodbye!")
            break
        print(f"Chef: {bot.ask(user_text)}")
if __name__ == "__main__":
    main()