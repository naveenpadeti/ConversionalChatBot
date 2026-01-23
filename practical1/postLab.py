import re
import random

# Memory to store user data
user_memory = {
    "name": None
}

# Synonym-based patterns and responses
patterns = [
    # Greeting synonyms
    (r"(hi|hello|hey|greetings)",
     ["Hello! 😊", "Hi there!", "Hey! Nice to meet you."]),

    # Ask name
    (r"(my name is|i am)\s+(\w+)",
     ["Nice to meet you, {name}! 😊"]),

    # Small talk
    (r"(what is your age|how old are you)",
     ["I don't have an age. I'm a program 🤖"]),

    (r"(where are you from)",
     ["I live inside your computer 💻"]),

    (r"(what can you do|your purpose)",
     ["I can chat with you using simple rules and patterns!"]),

    # Menu option
    (r"(help|menu|commands)",
     ["Commands:\n"
      "- Greetings (hi, hello)\n"
      "- Tell name (my name is ...)\n"
      "- Ask age\n"
      "- Ask origin\n"
      "- Calculate expressions\n"
      "- Exit (bye)"]),

    # Exit
    (r"(bye|exit|quit)",
     ["Goodbye! 👋", "See you later!", "Take care!"])
]

fallback_responses = [
    "Sorry, I didn't understand that 😕",
    "Can you try saying it differently?",
    "I'm still learning!"
]

# Numeric calculation feature
def calculate_expression(text):
    match = re.search(r"calculate\s+(\d+)\s*([\+\-\*/])\s*(\d+)", text)
    if match:
        num1 = int(match.group(1))
        operator = match.group(2)
        num2 = int(match.group(3))

        if operator == '+':
            return f"Result: {num1 + num2}"
        elif operator == '-':
            return f"Result: {num1 - num2}"
        elif operator == '*':
            return f"Result: {num1 * num2}"
        elif operator == '/':
            return f"Result: {num1 / num2}"

    return None

def chatbot_response(user_input):
    user_input = user_input.lower()

    # Check for calculation
    calc_result = calculate_expression(user_input)
    if calc_result:
        return calc_result

    # Pattern matching
    for pattern, responses in patterns:
        match = re.search(pattern, user_input)
        if match:
            response = random.choice(responses)

            # Store name in memory
            if "name is" in user_input or "i am" in user_input:
                user_memory["name"] = match.group(2)
                response = response.format(name=user_memory["name"])

            return response

    # Use memory if name is stored
    if user_memory["name"]:
        return f"{user_memory['name']}, " + random.choice(fallback_responses)

    return random.choice(fallback_responses)

# Chat loop
print("Chatbot: Hello! Type 'help' to see commands.")

while True:
    user_input = input("You: ")

    response = chatbot_response(user_input)
    print("Chatbot:", response)

    if re.search(r"(bye|exit|quit)", user_input.lower()):
        break
