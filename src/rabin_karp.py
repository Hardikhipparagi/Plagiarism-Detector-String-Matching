def rabin_karp_search(text, pattern):
    """
    Rabin-Karp String Matching Algorithm
    Returns all positions where pattern occurs.
    """

    d = 256          # Number of characters
    q = 101          # Prime number

    n = len(text)
    m = len(pattern)

    p_hash = 0
    t_hash = 0

    h = 1

    matches = []

    # Calculate h = pow(d, m-1) % q
    for i in range(m - 1):
        h = (h * d) % q

    # Initial hash values
    for i in range(m):
        p_hash = (d * p_hash + ord(pattern[i])) % q
        t_hash = (d * t_hash + ord(text[i])) % q

    # Slide pattern over text
    for i in range(n - m + 1):

        if p_hash == t_hash:

            if text[i:i+m] == pattern:
                matches.append(i)

        if i < n - m:

            t_hash = (
                d * (t_hash - ord(text[i]) * h)
                + ord(text[i + m])
            ) % q

            if t_hash < 0:
                t_hash += q

    return matches