# Import required libraries
import re
from collections import Counter



# Helper Function

# Cleans text and returns only words (no punctuation, lowercase)
def clean_words(text):
    return re.findall(r"\b[a-zA-Z]+\b", text.lower())



# 1. Count Specific Word

def count_specific_word(text, search_word):
    words = clean_words(text)
    count = 0

    # Loop through words and count matches
    for word in words:
        if word == search_word.lower():
            count += 1

    return count



# 2. Most Common Word

def identify_most_common_word(text):
    words = clean_words(text)

    # Edge case: empty text
    if text == "" or len(words) == 0:
        return None
    else:
        word_counts = Counter(words)
        return word_counts.most_common(1)[0][0]



# 3. Average Word Length

def calculate_average_word_length(text):
    words = clean_words(text)

    # Edge case: empty text
    if text == "" or len(words) == 0:
        return 0
    else:
        total_length = 0

        # Add up all word lengths
        for word in words:
            total_length += len(word)

        return total_length / len(words)



# 4. Count Paragraphs

def count_paragraphs(text):
    # Edge case
    if text == "":
        return 1
    else:
        paragraphs = text.strip().split("\n\n")
        return len(paragraphs)



# 5. Count Sentences

def count_sentences(text):
    # Edge case
    if text == "":
        return 1
    else:
        sentences = re.findall(r"[.!?]", text)
        return len(sentences)



# Main Program


# Read the news article file
with open("news_article.txt", "r", encoding="utf-8") as file:
    article_text = file.read()

# Control variable for while loop
running = True

# While loop allows repeated searches
while running:
    # Get user input
    search_word = input("Enter a word to count: ")

    # Run analysis functions
    specific_word_count = count_specific_word(article_text, search_word)
    most_common_word = identify_most_common_word(article_text)
    average_word_length = calculate_average_word_length(article_text)
    paragraph_count = count_paragraphs(article_text)
    sentence_count = count_sentences(article_text)

    # Display results
    print("\nText Analysis Results")
    print("----------------------")
    print(f"The word '{search_word}' appears {specific_word_count} times.")
    print(f"The most common word is: {most_common_word}")
    print(f"The average word length is: {average_word_length:.2f}")
    print(f"The number of paragraphs is: {paragraph_count}")
    print(f"The number of sentences is: {sentence_count}")

    # Ask user if they want to continue
    answer = input("\nWould you like to search another word? yes/no: ")

    # Conditional (if/else)
    if answer.lower() == "yes":
        running = True
    else:
        running = False