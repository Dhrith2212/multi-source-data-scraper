def tag_topics(text):

    keywords = [
        "machine",
        "learning",
        "data",
        "model",
        "algorithm",
        "ai",
        "science"
    ]

    tags = []

    for word in keywords:

        if word in text.lower():

            tags.append(word)

    return tags