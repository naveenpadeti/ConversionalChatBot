# -------------------------------
# Intent Classification using Logistic Regression
# -------------------------------

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

# -------- Dataset (5 intents) --------
data = [
    # Greeting
    ("hello", "greeting"),
    ("hi", "greeting"),
    ("good morning", "greeting"),
    ("hey there", "greeting"),

    # Goodbye
    ("bye", "goodbye"),
    ("see you later", "goodbye"),
    ("goodbye", "goodbye"),
    ("take care", "goodbye"),

    # Book flight
    ("book a flight to Delhi", "book_flight"),
    ("I want to book a ticket", "book_flight"),
    ("reserve a flight", "book_flight"),
    ("book flight to Mumbai", "book_flight"),

    # Cancel flight
    ("cancel my flight", "cancel_flight"),
    ("I want to cancel my booking", "cancel_flight"),
    ("cancel ticket", "cancel_flight"),
    ("abort flight reservation", "cancel_flight"),

    # Check weather
    ("what is the weather today", "check_weather"),
    ("weather in Delhi", "check_weather"),
    ("is it raining", "check_weather"),
    ("today's weather forecast", "check_weather")
]

# Split text and labels
texts = [text for text, label in data]
labels = [label for text, label in data]

# -------- Train-Test Split --------
X_train, X_test, y_train, y_test = train_test_split(
    texts, labels, test_size=0.25, random_state=42
)

# -------- Feature Extraction --------
vectorizer = TfidfVectorizer()
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# -------- Train Logistic Regression Model --------
model = LogisticRegression(max_iter=1000)
model.fit(X_train_vec, y_train)

# -------- Predictions --------
y_pred = model.predict(X_test_vec)

# -------- Evaluation --------
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)
print("\nClassification Report:\n", classification_report(y_test, y_pred))


# -------- Test on Custom Input --------
def predict_intent(sentence):
    vec = vectorizer.transform([sentence])
    return model.predict(vec)[0]


print("\nSample Predictions:")
print("Input: 'book my ticket' → Intent:", predict_intent("book my ticket"))
print("Input: 'bye bye' → Intent:", predict_intent("bye bye"))
print("Input: 'weather tomorrow' → Intent:", predict_intent("weather tomorrow"))
