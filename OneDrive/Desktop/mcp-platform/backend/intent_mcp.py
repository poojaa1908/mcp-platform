def detect_intents(text: str):
    t = text.lower()
    intents = []

    if any(x in t for x in ["add", "sum", "plus"]):
        intents.append("MATH")

    if any(x in t for x in ["time", "date"]):
        intents.append("TIME")

    if not intents:
        intents.append("TEXT")

    return intents
