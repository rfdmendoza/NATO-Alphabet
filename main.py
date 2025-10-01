

import pandas
alphabet=pandas.read_csv("nato_phonetic_alphabet.csv")
alphabet_dict = {row.letter:row.code for (index, row) in alphabet.iterrows()}

while True:
    try:
        input_word = input("Enter your word: ").upper()
        letter_list = list(input_word)
        processed_word = [alphabet_dict[letter] for letter in letter_list]
    except KeyError:
        print("Sorry only letters are accepted as input.")
    else:
        # processed_word =[code for letter in letter_list for key,code in alphabet_dict.items() if letter == key]
        print(processed_word)
        break