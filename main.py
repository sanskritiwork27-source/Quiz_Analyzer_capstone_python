"""Entry point of the Quiz Analyzer (Kunal Verma). Run: python main.py"""
from analyzer import show_ranking, show_weak_topics
from question import load_questions
from quiz_engine import run_quiz, show_score
from result_manager import save_result
from visualizer import plot_histogram

MENU = """
========== QUIZ ANALYZER ==========
 1. Take a quiz
 2. Show weak topics
 3. Show student ranking
 4. Show score histogram
 5. Exit
==================================="""


def take_quiz():
    name = input("\nEnter your name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    questions = load_questions()
    score, total, topic_results = run_quiz(questions)
    show_score(name, score, total)
    save_result(name, score, total, topic_results)
    print("Result saved to results.csv")


def main():
    while True:
        print(MENU)
        choice = input("Choose an option (1-5): ").strip()
        if choice == "1":
            take_quiz()
        elif choice == "2":
            show_weak_topics()
        elif choice == "3":
            show_ranking()
        elif choice == "4":
            plot_histogram()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
