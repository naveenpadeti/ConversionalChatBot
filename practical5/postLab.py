import tkinter as tk
import datetime
import nltk
import numpy as np
from nltk.corpus import wordnet
from nltk.tokenize import word_tokenize
from textblob import TextBlob
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ---------------- KNOWLEDGE BASE ----------------
questions = [
    "hi",
    "how are you",
    "what is your name",
    "i am feeling sad",
    "what can you do",
    "bye"
]

responses = [
    "Hello! How can I help you?",
    "I'm doing well. How about you?",
    "I am an advanced retrieval-based chatbot.",
    "I'm really sorry you're feeling this way. I'm here for you.",
    "I can chat, understand emotions, and retrieve relevant answers.",
    "Goodbye! Take care."
]

# ---------------- SYNONYM EXPANSION ----------------
def expand_with_synonyms(text):
    tokens = word_tokenize(text)
    expanded = tokens[:]

    for word in tokens:
        for syn in wordnet.synsets(word):
            for lemma in syn.lemmas():
                expanded.append(lemma.name().replace("_", " "))

    return " ".join(set(expanded))

# ---------------- TF-IDF (UNIGRAM + BIGRAM) ----------------
vectorizer = TfidfVectorizer(ngram_range=(1, 2))
tfidf_matrix = vectorizer.fit_transform(questions)

# ---------------- CHAT HISTORY ----------------
def save_chat(user, bot):
    with open("chat_history.txt", "a") as f:
        f.write(f"{datetime.datetime.now()}\n")
        f.write(f"You: {user}\n")
        f.write(f"Bot: {bot}\n\n")

# ---------------- CHATBOT LOGIC ----------------
def chatbot_response(user_input):
    # Sentiment detection
    sentiment = TextBlob(user_input).sentiment.polarity
    if sentiment < -0.4:
        response = "I understand this might be difficult. You're not alone."
        save_chat(user_input, response)
        return response

    expanded_input = expand_with_synonyms(user_input)
    user_vector = vectorizer.transform([expanded_input])

    similarities = cosine_similarity(user_vector, tfidf_matrix)[0]
    top_indices = similarities.argsort()[-3:][::-1]

    reply = "Top responses:\n"
    for rank, idx in enumerate(top_indices, 1):
        reply += f"{rank}. {responses[idx]} (Score: {similarities[idx]:.2f})\n"

    save_chat(user_input, reply)
    return reply

# ---------------- GUI USING TKINTER ----------------
def send_message():
    user_input = entry.get()
    chat_area.insert(tk.END, f"You: {user_input}\n")
    bot_reply = chatbot_response(user_input)
    chat_area.insert(tk.END, f"Bot: {bot_reply}\n\n")
    entry.delete(0, tk.END)

# GUI Window
root = tk.Tk()
root.title("Advanced Chatbot")

chat_area = tk.Text(root, height=20, width=60)
chat_area.pack()

entry = tk.Entry(root, width=50)
entry.pack(side=tk.LEFT, padx=10)

send_btn = tk.Button(root, text="Send", command=send_message)
send_btn.pack(side=tk.RIGHT)

root.mainloop()
