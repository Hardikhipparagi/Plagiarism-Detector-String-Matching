def plagiarism_percentage(common_words, total_words):
    """
    Percentage based on word overlap.
    """

    if total_words == 0:
        return 0

    score = (common_words / total_words) * 100

    return round(score, 2)