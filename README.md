# Hacknet

A 2 player terminal hacking game i made in python . you both share one keyboard. one person sets up the terminal and the other tries to break in.
# Planning on adding ability to play against COM in the future for single player AND multiplayer via online connection

## how to run

you need python 3 installed. open a terminal in the folder with the file and run:

```
python breach.py
```

## how to play

admin goes first. type in 8 words, letters only, 4 to 8 letters long, and every word has to be the same length as the first one. then pick one of them as the password. the screen clears after that so the hacker should look away till it's done.

the hacker gets 4 tries to guess the password from the list.

after every wrong guess you get two clues:

1. likeness, which is how many letters are in the right spot
2. a pattern with the letters you've found so far, and * for the ones still hidden

type dud instead of a guess to remove one wrong word from the list. you only get one dud per game and it doesn't cost a try. guessing a word that isn't in the list or one you already guessed doesn't cost a try either.

when the game ends it shows every guess and how close each one was.

there's a tutorial built in too if you get lost.

# NOTE THIS IS NOT THE FINAL VERSION MANY UPDATES WILL COME IN THE FUTURE INCLUDING ADDING A CUSTOM GUI
Thanks for playing
