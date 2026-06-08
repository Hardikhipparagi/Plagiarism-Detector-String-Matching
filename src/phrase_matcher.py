def extract_matching_phrases(tokens1, tokens2, min_length=3):
    """
    Find matching phrases between two token lists.
    """

    matches = []

    for i in range(len(tokens1) - min_length + 1):

        phrase = " ".join(tokens1[i:i + min_length])

        submitted_text = " ".join(tokens2)

        if phrase in submitted_text:
            matches.append(phrase)

    return list(set(matches))