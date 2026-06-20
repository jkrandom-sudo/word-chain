"""Core logic for Word Chain."""
import random

WORDS = {
    "easy": {"apple", "eagle", "earth", "tiger", "rabbit", "tree", "egg", "goat", "train", "night"},
    "normal": {"apple", "eagle", "earth", "tiger", "rabbit", "tree", "egg", "goat", "train", "night", "tower", "river", "rocket", "temple", "ember"},
    "hard": {"apple", "eagle", "earth", "tiger", "rabbit", "tree", "egg", "goat", "train", "night", "tower", "river", "rocket", "temple", "ember", "rhythm", "mirror", "needle", "engine", "orbit"},
}
DIFFICULTY_CONFIG = {
    "easy": {"rounds": 6, "bonus": 1},
    "normal": {"rounds": 8, "bonus": 2},
    "hard": {"rounds": 10, "bonus": 3},
}


def config(difficulty):
    return DIFFICULTY_CONFIG.get(difficulty, DIFFICULTY_CONFIG["normal"])


def word_bank(difficulty):
    return WORDS.get(difficulty, WORDS["normal"])


def normalize_word(text):
    return "".join(ch for ch in text.strip().lower() if ch.isalpha())


def starts_with_required(word, previous):
    if previous is None:
        return True
    return normalize_word(word).startswith(previous[-1])


def valid_word(word, previous, used, difficulty):
    word = normalize_word(word)
    if not word:
        return False
    return len(word) >= 3 and word in word_bank(difficulty) and word not in used and starts_with_required(word, previous)


def choose_start(difficulty, rng=None):
    rng = rng or random
    return rng.choice(sorted(word_bank(difficulty)))


def possible_words(previous, used, difficulty):
    return [word for word in sorted(word_bank(difficulty)) if valid_word(word, previous, used, difficulty)]


def score_for(difficulty, word, streak):
    return (len(normalize_word(word)) * 5 + streak * 10) * config(difficulty)["bonus"]


def final_rating(score):
    if score >= 300:
        return "legend"
    if score >= 150:
        return "master"
    if score > 0:
        return "learner"
    return "silent"
