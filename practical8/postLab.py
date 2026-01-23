from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

# Initialize VADER analyzer
analyzer = SentimentIntensityAnalyzer()

# Predefined responses
responses = {
    "positive": ["That's great! 😊", "Awesome! 😄", "Glad to hear that! 😃"],
    "neutral": ["Okay. 😐", "I see. 😶", "Alright. 😐"],
    "negative": ["I'm sorry to hear that. 😔", "That sounds tough. 😢", "I understand. 😟"]
}

# Function to generate response based on VADER sentiment
def sentiment_response(user_input):
    score = analyzer.polarity_scores(user_input)['compound']
    if score > 0.05:
        return responses["positive"][0]
    elif score < -0.05:
        return responses["negative"][0]
    else:
        return responses["neutral"][0]

# Interaction loop
while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Bot: Goodbye! 👋")
        break
    bot_reply = sentiment_response(user_input)
    print("Bot:", bot_reply)
