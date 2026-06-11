"""Text Analysis Script for News Articles"""

import re
from collections import Counter


def extract_words(text):
    """Extract words from text, removing punctuation."""
    words = []
    current_word = ""
    for char in text.lower():
        if char.isalnum():
            current_word += char
        elif current_word:
            words.append(current_word)
            current_word = ""
    if current_word:
        words.append(current_word)
    return words


def count_specific_word(text, search_word):
    """Count occurrences of a specific word (case-insensitive)."""
    if not text or not search_word:
        return 0
    
    text_lower = text.lower()
    search_word_lower = search_word.lower()
    count = 0
    start_pos = 0
    
    while True:
        pos = text_lower.find(search_word_lower, start_pos)
        if pos == -1:
            break
        count += 1
        start_pos = pos + 1
    
    return count


def identify_most_common_word(text):
    """Find the most common word in text."""
    if not text or text.strip() == "":
        return ""
    
    words = [w for w in extract_words(text) if w]
    if not words:
        return ""
    
    word_freq = Counter(words)
    return word_freq.most_common(1)[0][0]


def calculate_average_word_length(text):
    """Calculate average word length."""
    if not text or text.strip() == "":
        return 0.0
    
    words = [w for w in extract_words(text) if w]
    if not words:
        return 0.0
    
    total_len = 0
    for word in words:
        total_len += len(word)
    
    return round(total_len / len(words), 2)


def count_paragraphs(text):
    """Count paragraphs (separated by empty lines)."""
    if not text or text.strip() == "":
        return 1
    
    paragraphs = re.split(r'\n\s*\n', text.strip())
    count = 0
    idx = 0
    
    while idx < len(paragraphs):
        if paragraphs[idx].strip():
            count += 1
        idx += 1
    
    return max(1, count)


def count_sentences(text):
    """Count sentences (by . ! ?)."""
    if not text or text.strip() == "":
        return 1
    
    count = 0
    for char in text:
        if char in '.!?':
            count += 1
    
    return count if count > 0 else 1


def read_article_from_file(filename):
    """Read article from file."""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        return ""
    except Exception as e:
        print(f"Error reading file: {e}")
        return ""


def display_analysis_results(text, search_word=None):
    """Display all analysis results."""
    if not text or text.strip() == "":
        print("\nError: No text provided for analysis.")
        return
    
    print("\n" + "="*50)
    print("TEXT ANALYSIS RESULTS")
    print("="*50)
    
    if search_word:
        count = count_specific_word(text, search_word)
        print(f"\nWord '{search_word}' appears: {count} time(s)")
    
    most_common = identify_most_common_word(text)
    if most_common:
        occ = count_specific_word(text, most_common)
        print(f"\nMost Common Word: '{most_common}' ({occ} times)")
    
    print(f"Average Word Length: {calculate_average_word_length(text)} chars")
    print(f"Number of Paragraphs: {count_paragraphs(text)}")
    print(f"Number of Sentences: {count_sentences(text)}")
    print("="*50)


def main():
    """Main program."""
    print("\n" + "="*50)
    print("NEWS ARTICLE TEXT ANALYSIS")
    print("="*50)
    print("\nChoose input method:")
    print("1. Read from file")
    print("2. Enter text directly\n")
    
    choice = input("Enter choice (1 or 2): ").strip()
    article_text = ""
    
    if choice == "1":
        filename = input("Enter filename: ").strip()
        article_text = read_article_from_file(filename)
    elif choice == "2":
        print("Enter article text (type 'END' on new line when done):")
        lines = []
        while True:
            line = input()
            if line.upper() == "END":
                break
            lines.append(line)
        article_text = "\n".join(lines)
    else:
        print("Invalid choice.")
        return
    
    if article_text.strip():
        search_word = input("\nEnter word to search for (or press Enter to skip): ").strip()
        display_analysis_results(article_text, search_word if search_word else None)
        
        while True:
            resp = input("\nSearch for another word? (yes/no): ").strip().lower()
            if resp in ['yes', 'y']:
                word = input("Enter word: ").strip()
                if word:
                    print(f"'{word}' appears {count_specific_word(article_text, word)} time(s).")
            elif resp in ['no', 'n']:
                print("\nThank you for using Text Analysis Program!")
                break
            else:
                print("Please enter 'yes' or 'no'.")
    else:
        print("No text provided. Exiting.")


if __name__ == "__main__":
    main()