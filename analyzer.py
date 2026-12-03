import re
import math

def count_syllables(word):
    word = word.lower()
    count = 0
    vowels = "aeiouy"
    if word[0] in vowels:
        count += 1
    for index in range(1, len(word)):
        if word[index] in vowels and word[index - 1] not in vowels:
            count += 1
    if word.endswith("e"):
        count -= 1
    if count == 0:
        count = 1
    return count

def analyze_text(text):
    sentences = re.split(r'[.!?]+', text)
    sentences = [s for s in sentences if len(s.strip()) > 0]
    words = re.findall(r'\w+', text.lower())
    
    num_sentences = len(sentences)
    num_words = len(words)
    num_syllables = sum(count_syllables(w) for w in words)
    
    # Flesch Reading Ease
    # Formula: 206.835 - 1.015 * (total words / total sentences) - 84.6 * (total syllables / total words)
    if num_sentences > 0 and num_words > 0:
        readability = 206.835 - 1.015 * (num_words / num_sentences) - 84.6 * (num_syllables / num_words)
    else:
        readability = 0
        
    word_freq = {}
    stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'is', 'are', 'was', 'to', 'of', 'in'}
    for w in words:
        if w not in stop_words and len(w) > 2:
            word_freq[w] = word_freq.get(w, 0) + 1
    
    sorted_keywords = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)[:5]
    
    print("\n--- LexiMetric Analysis ---")
    print(f"Words:      {num_words}")
    print(f"Sentences:  {num_sentences}")
    print(f"Syllables:  {num_syllables}")
    print(f"Readability Score: {readability:.2f}")
    print("Top Keywords:")
    for k, v in sorted_keywords:
        print(f"  - {k}: {v}")
    print("---------------------------\n")

if __name__ == "__main__":
    sample_text = """
    LexiMetric is a powerful utility. It analyzes text efficiently and quickly.
    Readability scores help writers understand their audience better.
    Simplicity is the ultimate sophistication in technical documentation.
    """
    analyze_text(sample_text)