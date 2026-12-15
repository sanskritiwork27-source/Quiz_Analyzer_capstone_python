"""Question bank and answer checking (Arpita)."""
import json
import os

QUESTIONS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "questions.json")


def load_questions(filename=QUESTIONS_FILE):
    """Read all questions from the JSON file and return them as a list of dicts."""
    with open(filename, encoding="utf-8") as file:
        return json.load(file)


def check_answer(question, user_choice):
    """True if the option number chosen by the user (1-4) matches the stored answer."""
    return user_choice == question["answer"]
