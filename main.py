import sys
from stats import num_of_words, character_count, sorted_dictionaries, sort_alphabetical

def check_supplied_argument():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
check_supplied_argument()

def main():
    text = get_book_text(sys.argv[1])
    num_words = len(num_of_words(text))
    num_char = character_count(text)
    sorted_dict = sorted_dictionaries(num_char)
    
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {sys.argv[1]}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    sort_alphabetical(sorted_dict)
    print("============= END ==============")

def get_book_text(filepath):
    with open(filepath) as f:
        return f.read()
    
main()



