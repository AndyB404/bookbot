def num_of_words(text):
    return text.split()

def character_count(text):
    char_dict = {}
    for character in text:
        char_lower = character.lower()
        if char_lower not in char_dict:
            char_dict[char_lower] = 1
        else:
            char_dict[char_lower] += 1
    return char_dict
    
def sorted_dictionaries(char_dict):
    sorted_dict = []
    for char, num in char_dict.items():
        dict_pair = {"char": char, "num": num}
        sorted_dict.append(dict_pair)
    sorted_dict.sort(reverse=True, key=lambda d: d["num"])
    return sorted_dict

def sort_alphabetical(sorted_dict):
    for item in sorted_dict:
        if item["char"].isalpha():
            print(f"{item['char']}: {item['num']}")



