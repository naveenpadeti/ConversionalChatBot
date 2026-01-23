from textblob import TextBlob

# Predefined responses
positive_responses = [
    "That's great to hear! 😊",
    "Awesome! Keep it up!",
    "I'm glad you're feeling good!"
]

neutral_responses = [
    "Okay, I see.",
    "Alright.",
    "Thanks for sharing."
]

negative_responses = [
    "I'm sorry to hear that. 😔",
    "That sounds tough. I'm here to listen.",
    "I understand, take care!"
]

# Function to determine sentiment and respond
def sentiment_response(user_input):
    sentiment = TextBlob(user_input).sentiment.polarity
    if sentiment > 0:
        return positive_responses[0]  # Can pick randomly or cycle
    elif sentiment == 0:
        return neutral_responses[0]
    else:
        return negative_responses[0]

# Example interaction loop
while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Bot: Goodbye! 👋")
        break
    bot_reply = sentiment_response(user_input)
    print("Bot:", bot_reply)
