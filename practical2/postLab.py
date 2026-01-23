import spacy
from spacy.matcher import Matcher

nlp = spacy.load("en_core_web_sm")
matcher = Matcher(nlp.vocab)

# TIME patterns
time_pattern_1 = [
    {"IS_DIGIT": True},
    {"LOWER": {"IN": ["am", "pm"]}}
]

time_pattern_2 = [
    {"IS_DIGIT": True},
    {"TEXT": ":"},
    {"IS_DIGIT": True},
    {"LOWER": {"IN": ["am", "pm"]}}
]

time_pattern_3 = [
    {"LOWER": {"IN": ["morning", "afternoon", "evening", "night"]}}
]

matcher.add("TIME", [time_pattern_1, time_pattern_2, time_pattern_3])

text = input("Enter a sentence: ")
doc = nlp(text)

matches = matcher(doc)

times = []
for match_id, start, end in matches:
    times.append(doc[start:end].text)

print("\nExtracted TIME expressions:")
print(times)
