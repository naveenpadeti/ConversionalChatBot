# -------- SESSION MEMORY --------
session_memory = {
    "name": None,
    "favorite_city": None,
    "last_topic": None
}

def chatbot(user_input):
    user_input = user_input.lower()

    # Store user's name
    if "my name is" in user_input:
        name = user_input.split("my name is")[-1].strip()
        session_memory["name"] = name
        session_memory["last_topic"] = "name"
        return f"Nice to meet you, {name}!"

    # Store favorite city
    if "my favorite city is" in user_input:
        city = user_input.split("my favorite city is")[-1].strip()
        session_memory["favorite_city"] = city
        session_memory["last_topic"] = "city"
        return f"{city} sounds like a great place!"

    # Recall name
    if "what is my name" in user_input:
        if session_memory["name"]:
            return f"Your name is {session_memory['name']}."
        else:
            return "I don't know your name yet."

    # Recall favorite city
    if "what is my favorite city" in user_input:
        if session_memory["favorite_city"]:
            return f"Your favorite city is {session_memory['favorite_city']}."
        else:
            return "You haven't told me your favorite city yet."

    # Context-aware response
    if "tell me more" in user_input:
        if session_memory["last_topic"] == "city":
            return f"{session_memory['favorite_city']} is known for its culture and attractions."
        elif session_memory["last_topic"] == "name":
            return f"Your name, {session_memory['name']}, is nice!"
        else:
            return "Can you specify what you want to know more about?"

    # Exit
    if user_input in ["bye", "exit", "quit"]:
        return "Goodbye! 👋"

    return "I didn't understand that."

# -------- CHAT LOOP --------
print("Chatbot: Hello! I can remember things during this session.")

while True:
    user_input = input("You: ")
    response = chatbot(user_input)
    print("Chatbot:", response)

    if user_input.lower() in ["bye", "exit", "quit"]:
        break
