def word_frequency(text):
    words = text.lower().split()
    frequencies = {}

    for word in words:
        if word in frequencies:
            frequencies[word] = frequencies[word] + 1
        else:
            frequencies[word] = 1

    sorted_words = sorted(frequencies.items(), key=lambda item: item[1], reverse=True)

    top_5 = dict(sorted_words[:5])

    top_5_total = 0
    for count in top_5.values():
        top_5_total = top_5_total + count

    total_words = len(words)

    proportion = (top_5_total / total_words) * 100

    print("Top 5:", top_5)
    print("Total number of words:", total_words)
    print("Proportion of 5 most common words:", top_5_total, "/", total_words, "=", proportion, "%")