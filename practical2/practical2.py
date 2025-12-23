import spacy
from spacy.matcher import Matcher

# Load English language model
nlp = spacy.load("en_core_web_sm")

# Initialize the Matcher with the shared vocabulary
matcher = Matcher(nlp.vocab)

# -------- LOCATION PATTERNS --------
# Pattern 1: Proper noun locations (e.g., "New York", "Paris")
location_pattern_1 = [
    {"POS": "PROPN"},
    {"POS": "PROPN", "OP": "*"}
]

# Pattern 2: Locations with prepositions (e.g., "in London")
location_pattern_2 = [
    {"LOWER": {"IN": ["in", "at", "from"]}},
    {"POS": "PROPN"},
    {"POS": "PROPN", "OP": "*"}
]

matcher.add("LOCATION", [location_pattern_1, location_pattern_2])

# -------- DATE PATTERNS --------
# Pattern 1: Absolute dates (e.g., "12 June 2024")
date_pattern_1 = [
    {"LIKE_NUM": True},
    {"IS_ALPHA": True},
    {"LIKE_NUM": True}
]

# Pattern 2: Month + year (e.g., "June 2024")
date_pattern_2 = [
    {"IS_ALPHA": True},
    {"LIKE_NUM": True}
]

# Pattern 3: Relative dates (e.g., "last week", "next year")
date_pattern_3 = [
    {"LOWER": {"IN": ["last", "next", "this"]}},
    {"LOWER": {"IN": ["week", "month", "year", "day"]}}
]

matcher.add("DATE", [date_pattern_1, date_pattern_2, date_pattern_3])

# -------- TEST TEXT --------
text = "I traveled to New York in June 2024 and moved to Paris last year."

doc = nlp(text)

# Apply matcher
matches = matcher(doc)

# Print results
for match_id, start, end in matches:
    label = nlp.vocab.strings[match_id]
    span = doc[start:end]
    print(f"{label}: {span.text}")
