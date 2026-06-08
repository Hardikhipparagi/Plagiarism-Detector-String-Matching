def read_document(filepath):
    """
    Reads text from a file and returns it as a string.
    """

    with open(filepath, "r", encoding="utf-8") as file:
        content = file.read()

    return content