import re

# FSM States
START = "START"
ORIGIN = "ORIGIN"
DESTINATION = "DESTINATION"
DATE = "DATE"

def extract_travel_info(sentence):
    tokens = sentence.lower().split()
    state = START

    origin = None
    destination = None
    date = None

    for i, token in enumerate(tokens):
        if state == START:
            if token == "from":
                state = ORIGIN
            elif token == "to":
                state = DESTINATION
            elif token in ["on", "at"]:
                state = DATE

        elif state == ORIGIN:
            origin = tokens[i]
            state = START

        elif state == DESTINATION:
            destination = tokens[i]
            state = START

        elif state == DATE:
            date = tokens[i]
            state = START

    return origin, destination, date


# Input
query = input("Enter travel query: ")

origin, destination, date = extract_travel_info(query)

# Output
print("\nExtracted Travel Details:")
print("Origin:", origin)
print("Destination:", destination)
print("Date:", date)
