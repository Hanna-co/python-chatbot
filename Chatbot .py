# --------------------------------------------------
# Name: Hanna Amare
#Date : 05/03/2026
# Course: CSC101
# chatbot.py
# Skeleton code for the Python Chatbot Project
# Follows required project structure and class design
# --------------------------------------------------
import random

class Chatbot:
    """A simple command-line chatbot framework."""

    def __init__(self, name):
        """Initialize bot name, memory storage, and active flag."""
        self.name = name
        self.memory = {}      # Dictionary to store user data
        self.active = True    # Controls conversation loop
        

    def greet_user(self):
        """Greet the user and collect/store their name."""
        # TODO: Print greeting
        # TODO: Ask for user's name
        # TODO: Store name in memory dictionary
        # TODO: Acknowledge user by name
        print(f"{self.name}: Hello! I'm {self.name}. What's your name?")
        user_name = input("You: ")
        self.memory["name"] = user_name
        print(f"{self.name}: Nice to meet you, {user_name}!")

    def get_response(self, user_input):
        """
        Process user input and return an appropriate response.
        Should handle:
            hi → random greeting
            how are you → random status message
            bye → farewell
            name → recall stored user name
            color → ask and store favorite color
            favorite → recall favorite color
            exit → set active=False
        """
        # TODO: Clean user_input (lowercase, strip punctuation)
        # TODO: Write conditional logic for supported commands
        # TODO: Return a chatbot response string
        user_input = user_input.lower().strip(".,!?")
        greetings = ["Hey!", "Hi there!", "Hello!", "What's up?"]
        status = ["I'm doing great!", "Pretty good!", "I'm alright, how about you?.", "All good here!"]

        if user_input in ["hi", "hello"]:
            return random.choice(greetings)

        elif "how are you" in user_input:
            return random.choice(status)

        elif "bye" in user_input:
            return "Goodbye!"

        elif "name" in user_input:
            return f"Your name is {self.memory.get('name', 'unknown')}"

        elif "color" in user_input:
            color = input("What is your favorite color? ")
            self.memory["color"] = color
            return f"Got it! Your favorite color is {color}"

        elif "favorite" in user_input:
            return f"Your favorite color is {self.memory.get('color', 'not set yet')}"

        elif "exit" in user_input:
            self.active = False
            return "Alright, it was nice talking to you. See you later!"

        else:
            return "I didn't understand that."
        
    def chat(self):
        """Main conversation loop."""
        # TODO: Start loop while self.active is True
        # TODO: Prompt user for input
        # TODO: Call get_response()
        # TODO: Print bot response with prefix (e.g., PyBot: ...)
        while self.active:
            user_input = input("You: ")
            response = self.get_response(user_input)
            print(f"{self.name}: {response}")


def main():
    """Create a chatbot instance and begin conversation."""
    # TODO: Instantiate Chatbot with a bot name
    # TODO: Call greet_user()
    # TODO: Start chat loop
    bot = Chatbot("PyBot")
    bot.greet_user()
    bot.chat()


if __name__ == "__main__":
    main()
