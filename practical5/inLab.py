import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ---------------- KNOWLEDGE BASE ----------------
questions = [
    "hi",
    "how are you",
    "what is your name",
    "what can you do",
    "bye"
]

responses = [
    "Hello! How can I help you?",
    "I'm doing great! Thanks for asking.",
    "I am a retrieval-based chatbot.",
    "I can answer simple questions using similarity matching.",
    "Goodbye! Have a nice day."
]

# ---------------- TF-IDF SETUP ----------------
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(questions)

# ---------------- CHAT FUNCTION ----------------
def chatbot(user_input):
    user_vector = vectorizer.transform([user_input])
    similarities = cosine_similarity(user_vector, tfidf_matrix)
    best_match_index = np.argmax(similarities)

    # Threshold to handle unknown queries
    if similarities[0][best_match_index] < 0.2:
        return "Sorry, I didn't understand that."

    return responses[best_match_index]

# ---------------- CHAT LOOP ----------------
print("🤖 Retrieval-Based Chatbot (TF-IDF)")
print("Type 'bye' to exit\n")

while True:
    user_input = input("You: ")
    reply = chatbot(user_input)
    print("Bot:", reply)

    if user_input.lower() == "bye":
        break
