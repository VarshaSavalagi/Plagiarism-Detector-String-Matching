from collections import Counter


def calculate_similarity(text1, text2):

    words1 = text1.split()
    words2 = text2.split()

    set1 = set(words1)
    set2 = set(words2)

    common = set1.intersection(set2)

    similarity = (
        len(common)
        / max(len(set1), len(set2))
    ) * 100

    return round(similarity, 2)