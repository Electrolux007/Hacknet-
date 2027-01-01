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
