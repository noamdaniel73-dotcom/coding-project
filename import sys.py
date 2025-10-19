import sys
import string

def words_from_file(file_name):
    with open(file_name, encoding="utf-8") as file:
        text = file.read()

    raw_words = text.split()
    words = [word.strip(string.punctuation).lower() for word in raw_words if word.strip(string.punctuation)]
    return words

def count_word(words):
    word_freq = {}
    for word in words:
        word_freq[word] = word_freq.get(word, 0) + 1
    return word_freq

def main(file_name, top_n):
    word_freq = count_word(words_from_file(file_name))
    sorted_freq = sorted(word_freq.items(), key=lambda word_count: word_count[1], reverse=True)
    
    for i in range(min(top_n, len(sorted_freq))):
        word, count = sorted_freq[i]
        print(f"word '{word}' {count} times")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(f"Usage: python {sys.argv[0]} <file_name> <top_n>")
    else:
        file_name = sys.argv[1]
        try:
            top_n = int(sys.argv[2])
            if top_n > 0:
                main(file_name, top_n)
            else:
                print("Error: top_n must be positive")
        except ValueError:
            print("Error: top_n must be an integer")
