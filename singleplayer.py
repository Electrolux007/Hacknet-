import random

import requests


def singleplayer():
    from hacknet import hacker_turn
    len = pick_len()
    words = get_words(len)
    real_world = choose_word_sp(words)
    hacker_turn(real_world, words)


def pick_len():
    len = random.randrange(4, 9)
    return len


def get_words(length):
    attempts = 0
    while attempts < 5:
        attempts += 1
        words = []
        try:
            parameters = {"number": "8", "length": length}
            r = requests.get("https://random-word-api.herokuapp.com/word", params=parameters, timeout=10)
            r.raise_for_status()
            for x in  r.json():
                words.append(x.upper())
            return words
        
        except requests.HTTPError:
            print("An error occured try again")
            
        except requests.ConnectionError, requests.Timeout:
            print("Network timed out, check your internet and try again")


def choose_word_sp(words):
    return random.choice(words)

