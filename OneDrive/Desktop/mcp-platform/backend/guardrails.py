BAD_WORDS = ["hack", "kill", "bomb", "attack"]

def check(text: str):
    for w in BAD_WORDS:
        if w in text.lower():
            return False, f"Blocked due to harmful word: {w}"
    return True, None
