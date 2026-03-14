def calculate_trust_score(data):

    score = 0

    if data["source_type"] == "pubmed":
        score += 5

    if data["source_type"] == "blog":
        score += 3

    if data["source_type"] == "youtube":
        score += 2

    if data["language"] == "en":
        score += 1

    return score