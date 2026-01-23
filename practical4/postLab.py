import re
import json
import time
import spacy

# ---------------- NLP SETUP ----------------
nlp = spacy.load("en_core_web_sm")

# ---------------- CONFIG ----------------
SESSION_TIMEOUT = 120  # seconds (2 minutes)
MEMORY_FILE = "session_memory.json"

# ---------------- LOAD MEMORY ----------------
def load_memory():
    try:
        with open(MEMORY_FILE, "r") as f:
            return json.load(f)
    except:
        return {
            "name": None,
            "age": None,
            "location": None,
            "favorite_food": None,
            "interests": None,
            "history": [],
            "last_active": time.time()
        }

memory = load_memory()

# ---------------- SAVE MEMORY ----------------
def save_memory():
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory, f, indent=4)

# ---------------- SESSION EXPIRATION ----------------
def check_session_expiry():
    if time.time() - memory["last_active"] > SESSION_TIMEOUT:
        print("Bot: Session expired. Memory cleared.")
        memory.clear()
        memory.update(load_memory())

# ---------------- NAME EXTRACTION ----------------
def extract_name(text):
    # Regex
    match = re.search(r"my name is (\w+)", text.lower())
    if match:
        return match.group(1).capitalize()

    # spaCy NER
    doc = nlp(text)
    for ent in doc.ents:
        if ent.label_ == "PERSON":
            return ent.text

    return None

# ---------------- CHATBOT LOGIC ----------------
def chatbot(user_input):
    check_session_expiry()
    memory["last_active"] = time.time()

    # Store conversation history (last 5)
    memory["history"].append(user_input)
    if len(memory["history"]) > 5:
        memory["history"].pop(0)

    text = user_input.lower()

    # -------- NAME --------
    name = extract_name(user_input)
    if name:
        memory["name"] = name
        save_memory()
        return f"Nice to meet you, {name}!"

    # -------- AGE --------
    age_match = re.search(r"i am (\d{1,3}) years old", text)
    if age_match:
        memory["age"] = age_match.group(1)
        save_memory()
        return f"Got it! You are {memory['age']} years old."

    # -------- LOCATION --------
    if "i live in" in text:
        memory["location"] = text.split("i live in")[-1].strip()
        save_memory()
        return f"Okay, you live in {memory['location']}."

    # -------- FAVORITE FOOD --------
    if "my favorite food is" in text:
        memory["favorite_food"] = text.split("my favorite food is")[-1].strip()
        save_memory()
        return f"{memory['favorite_food']} sounds delicious!"

    # -------- INTERESTS --------
    if "i like" in text:
        memory["interests"] = text.split("i like")[-1].strip()
        save_memory()
        return f"Nice! I’ll remember that you like {memory['interests']}."

    # -------- CONTEXTUAL RESPONSE USING HISTORY --------
    if "tell me about myself" in text:
        return (
            f"Name: {memory['name']}\n"
            f"Age: {memory['age']}\n"
            f"Location: {memory['location']}\n"
            f"Favorite Food: {memory['favorite_food']}\n"
            f"Interests: {memory['interests']}"
        )

    if "what did i say earlier" in text:
        return "Here are your last messages:\n" + "\n".join(memory["history"])

    # -------- EXIT --------
    if text in ["bye", "exit", "quit"]:
        save_memory()
        return "Goodbye! Memory saved. 👋"

    save_memory()
    return "I didn’t understand that."

# ---------------- CHAT LOOP ----------------
print("🤖 Smart Chatbot with Persistent Session Memory")

while True:
    user_input = input("You: ")
    response = chatbot(user_input)
    print("Bot:", response)

    if user_input.lower() in ["bye", "exit", "quit"]:
        break
