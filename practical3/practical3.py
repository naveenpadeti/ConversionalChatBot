import re


class TravelFSM:
    def __init__(self):
        self.state = "START"
        self.origin = []
        self.destination = []
        self.date = []

    def reset(self):
        self.state = "START"
        self.origin = []
        self.destination = []
        self.date = []

    def is_date_token(self, token):
        return bool(re.match(r"\d{1,4}", token)) or token.lower() in [
            "january", "february", "march", "april", "may", "june",
            "july", "august", "september", "october", "november", "december",
            "year", "week", "month"
        ]

    def process_token(self, token):
        token_lower = token.lower()

        if self.state == "START":
            if token_lower == "from":
                self.state = "ORIGIN"

        elif self.state == "ORIGIN":
            if token_lower == "to":
                self.state = "DESTINATION"
            else:
                self.origin.append(token)

        elif self.state == "DESTINATION":
            if token_lower in ["on", "in"]:
                self.state = "DATE"
            else:
                self.destination.append(token)

        elif self.state == "DATE":
            if self.is_date_token(token):
                self.date.append(token)

    def extract(self, text):
        self.reset()
        tokens = text.split()

        for token in tokens:
            self.process_token(token)

        return {
            "ORIGIN": " ".join(self.origin),
            "DESTINATION": " ".join(self.destination),
            "DATE": " ".join(self.date)
        }


# -------- TEST --------
text = "I traveled from Delhi to Mumbai on 12 June 2024"

fsm = TravelFSM()
result = fsm.extract(text)

print(result)
