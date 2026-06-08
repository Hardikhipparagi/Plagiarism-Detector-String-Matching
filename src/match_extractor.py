def find_common_words(tokens1, tokens2):
    """
    Find common words between two documents.
    """

    common_words = list(set(tokens1) & set(tokens2))

    return sorted(common_words)