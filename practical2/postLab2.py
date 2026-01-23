import spacy
from spacy.matcher import Matcher

nlp = spacy.load("en_core_web_sm")
matcher = Matcher(nlp.vocab)

# Rule-based DATE pattern
date_pattern = [
    {"IS_DIGIT": True},
    {"LOWER": {"IN": [
        "january", "february", "march", "april", "may", "june",
        "july", "august", "september", "october", "november", "december"
    ]}}
]

matcher.add("DATE_RULE", [date_pattern])

text = input("Enter a sentence: ")
doc = nlp(text)

# --- Statistical NER ---
ner_entities = set()
for ent in doc.ents:
    if ent.label_ in ["DATE", "GPE", "LOC"]:
        ner_entities.add((ent.text, ent.label_))

# --- Rule-Based Matcher ---
rule_entities = set()
matches = matcher(doc)

for match_id, start, end in matches:
    rule_entities.add((doc[start:end].text, "DATE"))

# --- Combine results ---
combined_entities = ner_entities.union(rule_entities)

print("\nCombined Entities (NER + Matcher):")
for entity, label in combined_entities:
    print(f"{entity} → {label}")
