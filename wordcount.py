def count_words(text: str) -> int:
    """Count whitespace-separated words in text.

    Whitespace means any of: space, tab, newline.
    Consecutive whitespace is treated as a single separator.
    """
    count = 0
    in_word = False

    for char in text:
        if char == ' ' or char == '\t' or char == '\n':
            if in_word:
                count += 1
                in_word = False
        else:
            in_word = True

    if in_word:
        count += 1

    return count