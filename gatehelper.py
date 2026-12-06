def answer(text):
    if not text:
        return "Gate fixture chip, version one: the door is shut until you knock with words."
    return "Gate fixture chip, version one: I heard '%s' through the helper module." % text[:80]
