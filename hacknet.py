def main():
    print("WELCOME TO HACKNET!")
    print("ADMIN GOES FIRST")
    correct_word, words_list = admin_turn()
    new_page()
    print(correct_word, words_list)
    hacker_turn(correct_word, words_list)
    
# CODE FOR THE ADMIN PROCESS
def admin_turn():
    print("Hello Admin, time to enter your words")
    real_words = []
    
    
    while len(real_words) < 8:
        print(f"Enter word now {8 - len(real_words)} remaining")
        unchecked_word = input("Word: ").strip().upper()
        check = word_check(unchecked_word, real_words)
        
        if check == False:
            continue
        else:
            if len(real_words) == 0:
                unchecked_word = [unchecked_word]
                real_words += unchecked_word
            else:
                if second_check(unchecked_word, real_words):
                    print("All words must be the same number of letters")
                    continue
                else:
                    unchecked_word = [unchecked_word]
                    real_words += unchecked_word
                    
    chosen_word = choose_word(real_words)
    return chosen_word, real_words

# Code for the Hacker process
def hacker_turn(encrypted, real_words):
    attempts = 0
    pattern_length = len(encrypted)
    
    while attempts <= 3:
        print(f"Attempts left: {4 - attempts}")
        print(real_words)
        print("*"*pattern_length)
        guess = input("Take a guess out of the words in the list above: ").upper()
        attempts += 1
        if guess == encrypted and attempts == 1:
            print("Wow you really got that on your first try, congratulations you win!")
            break
        elif guess == encrypted and attempts == 3:
            print("Close one huh, congratulations you win!")
            break
        elif guess == encrypted:
            print("Congratulations you win!")
            break
        # elif guess == "dud":
        #     dudded_list = remove_dud(real_words,encrypted)  #Ability to remove duds finna add this later
        
        else:
            print("Wrong")
            continue
        
            




# Function to help check whether the word is valid
def word_check(w, real_words):
    if not(w.isalpha()):
        print("Every character must be a letter")
        
        return False
    
    elif not(4 <= len(w)  <= 8):
        print("Must be 4 to 8 words long")
        return False
    
    elif w in real_words:
        print("Word already added")
        return False
    
    else:
        print(w)
        return True
    
# Function to ensure all words are of same number of letters    
def second_check(w,real_words):
    for x in real_words:
        return len(w) != len(x)
        

def choose_word(real_words):
    print("Now choose your password")
    for _ in real_words:
        print(_)
    while True:
        chosen = input("Password will be: ").upper()
        if chosen in real_words:
            return chosen
        else:
            print("Word not in list")
            continue
        
        
def new_page():
    x = 0
    while x <= 50:
        print()
        x += 1

# def remove_dud(real_words, encrypted):
#     for x in real_words:
#         if x != encrypted:
#             return real_words.remove(x)
#         else:
#             continue
    

main()