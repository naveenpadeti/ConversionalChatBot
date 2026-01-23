import spacy
from spacy.matcher import Matcher

# Load English language model
nlp = spacy.load("en_core_web_sm")

# Create Matcher object
matcher = Matcher(nlp.vocab)

# Rule for LOCATION (Proper Nouns like New York, India, Hyderabad)
location_pattern = [
    {"POS": "PROPN"},
    {"POS": "PROPN", "OP": "?"}
]

# Rule for DATE (today, tomorrow, numbers + months)
date_pattern_1 = [
    {"LOWER": {"IN": ["today", "tomorrow", "yesterday"]}}
]

date_pattern_2 = [
    {"IS_DIGIT": True},
    {"LOWER": {"IN": [
        "january", "february", "march", "april", "may", "june",
        "july", "august", "september", "october", "november", "december"
    ]}}
]

# Add patterns to matcher
matcher.add("LOCATION", [location_pattern])
matcher.add("DATE", [date_pattern_1, date_pattern_2])

# Input text
text = input("Enter a sentence: ")

# Process text
doc = nlp(text)

# Apply matcher
matches = matcher(doc)

# Extract entities
locations = []
dates = []

for match_id, start, end in matches:
    label = nlp.vocab.strings[match_id]
    span = doc[start:end].text

    if label == "LOCATION":
        locations.append(span)
    elif label == "DATE":
        dates.append(span)

# Output
print("\nExtracted Entities:")
print("Locations:", locations)
print("Dates:", dates)
