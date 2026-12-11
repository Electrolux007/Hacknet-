# Hacknet

A 2-player terminal hacking game I made in Python. You both share one keyboard. One person sets up the terminal and the other tries to break in.

# Planning on adding the ability to play against COM in the future for single player, and multiplayer via online connection

## How to run

You need Python 3 installed. Open a terminal in the folder with the file and run:

```
python breach.py
```

## How to play

The admin goes first. Type in 8 words, letters only, 4 to 8 letters long, and every word has to be the same length as the first one. Then pick one of them as the password. The screen clears after that, so the hacker should look away till it's done.

The hacker gets 4 tries to guess the password from the list.

After every wrong guess you get two clues:

1. Likeness, which is how many letters are in the right spot
2. A pattern with the letters you've found so far, and * for the ones still hidden

Type dud instead of a guess to remove one wrong word from the list. You only get one dud per game and it doesn't cost a try. Guessing a word that isn't in the list, or one you already guessed, doesn't cost a try either.

When the game ends, it shows every guess and how close each one was.

There's a tutorial built in too if you get lost.

# Note: this is not the final version. Many updates will come in the future, including a custom GUI

Thanks for playing
