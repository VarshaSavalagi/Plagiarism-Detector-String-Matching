def rabin_karp(text, pattern, prime=101):

    matches = []

    d = 256

    n = len(text)
    m = len(pattern)

    p_hash = 0
    t_hash = 0
    h = 1

    for _ in range(m - 1):
        h = (h * d) % prime

    for i in range(m):
        p_hash = (d * p_hash + ord(pattern[i])) % prime
        t_hash = (d * t_hash + ord(text[i])) % prime

    for i in range(n - m + 1):

        if p_hash == t_hash:

            if text[i:i+m] == pattern:
                matches.append(i)

        if i < n - m:

            t_hash = (
                d * (t_hash - ord(text[i]) * h)
                + ord(text[i + m])
            ) % prime

            if t_hash < 0:
                t_hash += prime

    return matches