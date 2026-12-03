def normalize_tag(text):
    text = text.strip().lower()
    if not text:
        raise ValueError("Tag cannot be empty")
    return text