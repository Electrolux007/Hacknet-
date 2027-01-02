from tutorial import tutorial
from singleplayer import singleplayer


def main():
    print("WELCOME TO HACKNET!")
    while True:
        try:
            prompt = (
                input(
                    "Type Start to begin or type Help for a guide on how the game works or type Singleplayer to play alone "
                )
                .lower()
                .strip()
            )
            if prompt == "help":
                tutorial()
                continue
            elif prompt == "start":
                correct_word, words_list = admin_turn()
                new_page()
                hacker_turn(correct_word, words_list)
                break
            elif prompt == "singleplayer":
                singleplayer()
            else:
                continue
        except ValueError:
            continue


# CODE FOR THE ADMIN PROCESS
def admin_turn():
    print("ADMIN GOES FIRST")
    print("Hello Admin, time to enter your words")
    real_words = []

    while len(real_words) < 4:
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
    pattern = []
    history = {}
    dud_used = False
    won = False
    while len(pattern) != pattern_length:
        pattern.append("*")
    print("".join(pattern))
    while attempts <= 3:
        print(f"Attempts left: {4 - attempts}")
        print(real_words)
        print()
        guess = input("Take a guess out of the words in the list above: ").upper()

        index = 0
        likeness_count = 0
        if guess == encrypted:
            history[guess] = pattern_length
            won = True
            if attempts == 0:
                print(
                    "Wow you really got that on your first try, congratulations you win!"
                )
                break
            elif attempts == 3:
                print("Close one huh, congratulations you win!")
                break
            print("Congratulations you win!")
            break
        elif guess == "DUD":
            if dud_used:
                print("You already used your dud")
            elif remove_dud(real_words, encrypted, history):
                dud_used = True
                print("One dud word was removed")
            else:
                print("No dud words left to remove")
            print()
            continue
        elif guess not in real_words:
            print("Word not in list")
            print()
            continue
        elif guess in history:
            print("Word already guessed")
            print()
            continue
        elif guess != encrypted:
            attempts += 1
            while True and index < pattern_length:
                if guess[index] == encrypted[index]:
                    pattern[index] = guess[index]
                    likeness_count += 1
                    index += 1
                    continue
                else:
                    index += 1
                    continue
            history[guess] = likeness_count
            print(f"Likeness: {likeness_count}/{pattern_length}")
            print("".join(pattern))

    if not won:
        print("LOCKED OUT")
        print(f"The password was {encrypted}")
    show_summary(history, pattern_length, dud_used)
    exit()


# Function to help check whether the word is valid
def word_check(w, real_words):
    if not (w.isalpha()):
        print("Every character must be a letter")

        return False

    elif not (4 <= len(w) <= 8):
        print("Must be 4 to 8 words long")
        return False

    elif w in real_words:
        print("Word already added")
        return False

    else:
        print(w)
        return True


# Function to ensure all words are of same number of letters
def second_check(w, real_words):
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


def remove_dud(real_words, encrypted, history):
    for x in real_words:
        if x != encrypted and x not in history:
            real_words.remove(x)
            return True
    return False


def show_summary(history, pattern_length, dud_used):
    print()
    print("GUESSES")
    for word in history:
        print(f"{word}  Likeness: {history[word]}/{pattern_length}")
    print(f"Attempts used: {len(history)}")
    if dud_used:
        print("The dud was used")
    else:
        print("The dud was not used")


def exit():
    input("Enter anything to exit")

if __name__ == "__main__":
    main()
