import sys 
from stats import get_num_words
from stats import get_num_char
from stats import sort_on


def main():
    if len(sys.argv) <= 1:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]
    text = get_book_text(book_path)
    num_words = get_num_words(text)
    char =(get_num_char(text))

    print(f"Found {num_words} total words")
    sort_on(char)


def get_book_text(path):
    with open(path) as f:
        return f.read()


main()