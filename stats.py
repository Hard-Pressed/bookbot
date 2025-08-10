def get_book_text(path_to_book):
    with open(path_to_book, 'r') as file:
        return file.read()
    
def count_words(text):
    words = text.split()
    return len(words)

def count_characters(text):
    char_counts = {}
    for char in text.lower():
        if char in char_counts:
            char_counts[char] += 1
        else:
            char_counts[char] = 1
    return char_counts

def sort_character_counts(char_counts):
    sorted_list = []
    for char, count in char_counts.items():
        if char.isalpha():
            sorted_list.append({"char": char, "num": count})
    sorted_list.sort(key=lambda x: x["num"], reverse=True)
    return sorted_list

def main():
    book_text = get_book_text("books/frankenstein.txt")
    num_words = count_words(book_text)
    print(f"Found {num_words} total words")
    character_counts = count_characters(book_text)
    sorted_character_counts = sort_character_counts(character_counts)
    for item in sorted_character_counts:
        print(f"'{item['char']}: {item['num']}'")

if __name__ == "__main__":
    main()