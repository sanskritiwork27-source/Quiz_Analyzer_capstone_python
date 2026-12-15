"""Conducts the quiz and calculates scores (Kunal Verma)."""
import random

from question import check_answer
from result_manager import calculate_percentage

QUESTIONS_PER_QUIZ = 10


def ask_question(question, number):
    """Show one question and return the option number the user picks."""
    print(f"\nQ{number}. [{question['topic']}] {question['question']}")
    for i, option in enumerate(question["options"], start=1):
        print(f"   {i}. {option}")
    while True:
        raw = input(f"Your answer (1-{len(question['options'])}): ").strip()
        if raw.isdigit() and 1 <= int(raw) <= len(question["options"]):
            return int(raw)
        print("   Please enter a valid option number.")


def run_quiz(questions, num_questions=QUESTIONS_PER_QUIZ):
    """
    Run the quiz. Returns (score, total, topic_results) where
    topic_results looks like {"Python": [correct, attempted], ...}.
    """
    selected = random.sample(questions, min(num_questions, len(questions)))
    score = 0
    topic_results = {}

    for number, question in enumerate(selected, start=1):
        choice = ask_question(question, number)
        topic = question["topic"]
        topic_results.setdefault(topic, [0, 0])
        topic_results[topic][1] += 1          # attempted

        if check_answer(question, choice):
            score += 1
            topic_results[topic][0] += 1      # correct
            print("   Correct!")
        else:
            right = question["answer"]
            print(f"   Wrong. Correct answer: {right}. {question['options'][right - 1]}")

    return score, len(selected), topic_results


def show_score(name, score, total):
    """Print the score calculation."""
    percentage = calculate_percentage(score, total)
    print("\n------------- RESULT -------------")
    print(f"Student    : {name}")
    print(f"Score      : {score} / {total}")
    print(f"Calculation: {score} / {total} x 100 = {percentage}%")
    print("----------------------------------")
