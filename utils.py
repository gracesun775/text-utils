def count_words(text):
    """Return the number of words in a string."""
    if not text or not text.strip():
        return 0
    return len(text.split())


def reverse_words(text):
    """Return the string with word order reversed."""
    return " ".join(text.split()[::-1])


def capitalize_words(text):
    """Capitalize the first letter of each word."""
    return text.title()


def remove_duplicates(words):
    """Remove duplicate words from a list while preserving order."""
    seen = set()
    result = []
    for word in words:
        if word not in seen:
            seen.add(word)
            result.append(word)
    return result


def truncate(text, max_length, suffix="..."):
    """Truncate text to max_length characters, appending suffix if truncated."""
    if len(text) <= max_length:
        return text
    return text[: max_length - len(suffix)] + suffix
