def main():
    print("WELCOME TO HACKNET!")
    prompt = (
        input("Type Start to begin or type Help for a guide on how the game works ")
        .lower()
        .strip()
    )
    if prompt == "help":
        tutorial()
    elif prompt == "start":
        print("ADMIN GOES FIRST")
        correct_word, words_list = admin_turn()
        new_page()
        hacker_turn(correct_word, words_list)
    else:
        main()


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
        if guess == encrypted and attempts == 0:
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


# def remove_dud(real_words, encrypted):
#     for x in real_words:
#         if x != encrypted:
#             return real_words.remove(x)
#         else:
#             continue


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


def tutorial():
    print("""
============ HACKNET TUTORIAL ============

HOW THE GAME WORKS
Two players share one keyboard. The ADMIN sets up the
terminal. The HACKER tries to break in.

PART 1: THE ADMIN
1. Enter 8 words, one at a time.
2. Every word must follow these rules:
   • letters only, no numbers, spaces or symbols
   • 4 to 8 letters long
   • the same length as the first word
   • not already in the list
   Capital letters do not matter.
3. A word that breaks a rule is rejected and does not
   count. You will be asked for another one.
4. Choose one word from your list as the PASSWORD.
5. The screen clears so the hacker cannot see it.
   Hacker, look away until the admin is done!

PART 2: THE HACKER
You have 4 attempts to guess the password.
Each turn, type one word from the list.

After a wrong guess you get two clues:
• LIKENESS is how many letters match the password in
  the same position, like Likeness: 3/5
• The PATTERN shows the letters you have found. A *
  means that position is still hidden. Found letters
  stay revealed for the rest of the game.

For example, if the password is CRATE and you guess
TRACE, the likeness is 3/5 and the pattern is *RA*E

FREE GUESSES
These do not cost an attempt:
• a word that is not in the list
• a word you already guessed
• pressing Enter with nothing typed

THE DUD
Type DUD instead of a guess to remove one wrong word
from the list. You can use it ONCE per game, and it
does not cost an attempt.

WINNING AND LOSING
• Guess the password to get access and win.
• Use all 4 attempts without guessing it and the
  terminal locks. The password is revealed.
At the end you see every guess and its likeness.

Good luck!
==========================================
""")


main()
