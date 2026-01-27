import json
import datetime

# ---------- FSM STATES ----------
ASK_ORIGIN = "ASK_ORIGIN"
ASK_DESTINATION = "ASK_DESTINATION"
ASK_DATE = "ASK_DATE"
COMPLETE = "COMPLETE"

# ---------- MEMORY ----------
slots = {
    "origin": None,
    "destination": None,
    "date": None
}

state = ASK_ORIGIN

# ---------- KNOWN LOCATIONS ----------
KNOWN_LOCATIONS = [
    "new york",
    "los angeles",
    "san francisco",
    "hyderabad",
    "delhi",
    "mumbai",
    "Vijayawada",
    "Tirupati"
]

# ---------- DATE HANDLING ----------
def resolve_relative_date(text):
    today = datetime.date.today()
    text = text.lower()

    if text == "tomorrow":
        return str(today + datetime.timedelta(days=1))

    if text == "day after tomorrow":
        return str(today + datetime.timedelta(days=2))

    if text.startswith("next"):
        day_name = text.split()[1]
        weekdays = {
            "monday": 0, "tuesday": 1, "wednesday": 2,
            "thursday": 3, "friday": 4, "saturday": 5, "sunday": 6
        }
        if day_name in weekdays:
            days_ahead = (weekdays[day_name] - today.weekday() + 7) % 7
            days_ahead = 7 if days_ahead == 0 else days_ahead
            return str(today + datetime.timedelta(days=days_ahead))

    # Absolute date validation
    try:
        datetime.datetime.strptime(text, "%d %B")
        return text
    except:
        return None

# ---------- LOCATION EXTRACTION ----------
def extract_location(text):
    text = text.lower()
    for loc in KNOWN_LOCATIONS:
        if loc in text:
            return loc
    return None

# ---------- CONVERSATION FSM ----------
print("🤖 Travel Assistant")

while state != COMPLETE:

    if state == ASK_ORIGIN:
        user_input = input("Bot: Where are you travelling from?\nYou: ")
        location = extract_location(user_input)

        if location:
            slots["origin"] = location
            state = ASK_DESTINATION
        else:
            print("Bot: Please enter a valid location.")

    elif state == ASK_DESTINATION:
        user_input = input("Bot: Where do you want to go?\nYou: ")
        location = extract_location(user_input)

        if location:
            if location == slots["origin"]:
                print("Bot: Origin and destination cannot be the same.")
            else:
                slots["destination"] = location
                state = ASK_DATE
        else:
            print("Bot: Please enter a valid destination.")

    elif state == ASK_DATE:
        user_input = input("Bot: When do you want to travel?\nYou: ")
        resolved_date = resolve_relative_date(user_input)

        if resolved_date:
            slots["date"] = resolved_date
            state = COMPLETE
        else:
            print("Bot: Invalid date. Please try again.")

# ---------- EXPORT TO JSON ----------
with open("travel_details.json", "w") as f:
    json.dump(slots, f, indent=4)

print("\n✅ Travel Details Captured:")
print(slots)
print("\n📁 Data exported to travel_details.json")
