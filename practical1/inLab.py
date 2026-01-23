import re
import random

# Define patterns and responses
patterns = [
    (r"(hi|hello|hey)",
     ["Hello! 😊", "Hi there!", "Hey! How can I help you?"]),

    (r"(how are you|how r u)",
     ["I'm doing great! Thanks for asking 😄", "All good! What about you?"]),

    (r"(your name|who are you)",
     ["I'm a rule-based chatbot 🤖", "I am a simple chatbot built using pattern matching."]),

    (r"(help|support)",
     ["Sure! Tell me what you need help with.", "I'm here to help you 🙂"]),

    (r"(bye|exit|quit)",
     ["Goodbye! 👋", "See you later!", "Take care!"])
]

fallback_responses = [
    "Sorry, I didn't understand that 😕",
    "Can you please rephrase?",
    "I'm still learning. Try asking something else!"
]

def chatbot_response(user_input):
    user_input = user_input.lower()

    for pattern, responses in patterns:
        if re.search(pattern, user_input):
            return random.choice(responses)

    return random.choice(fallback_responses)

# Chat loop
print("Chatbot: Hello! Type 'bye' to exit.")

while True:
    user_input = input("You: ")

    response = chatbot_response(user_input)
    print("Chatbot:", response)

    if re.search(r"(bye|exit|quit)", user_input.lower()):
        break
