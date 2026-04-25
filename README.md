START

IMPORT required libraries (re, Counter)

DEFINE function to clean words
    convert text to lowercase
    remove punctuation
    return list of words

DEFINE function to count specific word
    loop through words
    if word matches search word
        increase count
    return count

DEFINE function to find most common word
    if text is empty
        return None
    count frequency of words
    return most frequent word

DEFINE function to calculate average word length
    if text is empty
        return 0
    loop through words
        add word lengths
    divide total length by number of words
    return result

DEFINE function to count paragraphs
    if text is empty
        return 1
    split text by empty lines
    return number of sections

DEFINE function to count sentences
    if text is empty
        return 1
    count punctuation marks (. ! ?)
    return count

READ text file into variable

SET running = True

WHILE running
    ask user for word
    call all analysis functions
    display results

    ask user if they want to continue
    IF yes
        keep running
    ELSE
        stop loop

END

This Python program performs text analysis on a news article by reading content from a text file and extracting useful insights.

The script includes several functions that analyze the text, such as counting how many times a specific word appears, identifying the most common word, calculating the average word length, counting paragraphs, and determining the number of sentences.

Regular expressions are used to clean the text by removing punctuation and ensuring accurate word processing. The program also handles edge cases, such as empty input, to prevent errors.

A while loop allows the user to repeatedly search for different words without restarting the program. The results are displayed clearly after each search.

Overall, the program demonstrates the use of functions, loops, conditionals, and string processing techniques in Python to perform natural language analysis.