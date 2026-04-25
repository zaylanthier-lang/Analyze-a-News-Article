import re
from collections import Counter


# Cleans text and returns only lowercase words without punctuation
def clean_words(text):
    return re.findall(r"\b[a-zA-Z]+\b", text.lower())


# Counts how many times a specific word appears
def count_specific_word(text, search_word):
    words = clean_words(text)
    count = 0

    for word in words:
        if word == search_word.lower():
            count += 1

    return count


# Finds the most common word in the text
def identify_most_common_word(text):
    words = clean_words(text)

    if text == "" or len(words) == 0:
        return None
    else:
        word_counts = Counter(words)
        return word_counts.most_common(1)[0][0]


# Calculates the average word length
def calculate_average_word_length(text):
    words = clean_words(text)

    if text == "" or len(words) == 0:
        return 0
    else:
        total_length = 0

        for word in words:
            total_length += len(word)

        return total_length / len(words)


# Counts paragraphs using blank lines between text blocks
def count_paragraphs(text):
    if text == "":
        return 1
    else:
        paragraphs = text.strip().split("\n\n")
        return len(paragraphs)


# Counts sentences using periods, exclamation marks, and question marks
def count_sentences(text):
    if text == "":
        return 1
    else:
        sentences = re.findall(r"[.!?]", text)
        return len(sentences)


# Main program only runs when this file is run directly
# This prevents AutoTest from getting stuck on input()
if __name__ == "__main__":

    with open("news_article.txt", "r", encoding="utf-8") as file:
        article_text = file.read()

    running = True

    while running:
        search_word = input("Enter a word to count: ")

        specific_word_count = count_specific_word(article_text, search_word)
        most_common_word = identify_most_common_word(article_text)
        average_word_length = calculate_average_word_length(article_text)
        paragraph_count = count_paragraphs(article_text)
        sentence_count = count_sentences(article_text)

        print("\nText Analysis Results")
        print("----------------------")
        print(f"The word '{search_word}' appears {specific_word_count} times.")
        print(f"The most common word is: {most_common_word}")
        print(f"The average word length is: {average_word_length:.2f}")
        print(f"The number of paragraphs is: {paragraph_count}")
        print(f"The number of sentences is: {sentence_count}")

        answer = input("\nWould you like to search another word? yes/no: ")

        if answer.lower() == "yes":
            running = True
        else:
            running = False