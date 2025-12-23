import re
import random

patterns = {
    r"hi|hello|hey": [
        "Hello!",
        "Hi there!",
        "Hey! How can I help you?"
    ],
    r"what is your name": [
        "I'm a rule-based chatbot.",
        "You can call me ChatBot!"
    ],
    r"how are you": [
        "I'm doing great!",
        "All systems running smoothly."
    ],
    r"bye|exit|quit": [
        "Goodbye!",
        "See you later!",
        "Have a nice day!"
    ]
}


def chatbot_response(user_input):
    user_input = user_input.lower()

    for pattern, responses in patterns.items():
        if re.search(pattern, user_input):
            return random.choice(responses)

    return "Sorry, I don't understand that."


while True:
    user_input = input("You: ")
    response = chatbot_response(user_input)
    print("Bot:", response)

    if re.search(r"bye|exit|quit", user_input.lower()):
        break
