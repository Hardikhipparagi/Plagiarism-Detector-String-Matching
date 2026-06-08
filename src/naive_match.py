def naive_search(text, pattern):
    """
    Naive String Matching Algorithm

    Returns all starting positions where
    pattern occurs in text.
    """

    matches = []

    n = len(text)
    m = len(pattern)

    for i in range(n - m + 1):

        if text[i:i+m] == pattern:
            matches.append(i)

    return matches