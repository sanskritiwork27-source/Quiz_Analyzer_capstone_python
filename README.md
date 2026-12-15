# Quiz_Analyzer_capstone_python
# Quiz Analyzer

A modular Python command-line application that conducts interactive quizzes, stores student performance permanently, analyzes topic-level weaknesses, ranks participants, and plots score distributions.

## Team and Modules

| Member | Files | Module Role |
|---|---|---|
| Arpita | `questions.json`, `question.py` | Question bank and answer checking |
| Kunal Verma | `quiz_engine.py`, `main.py` | Conducts the quiz and calculates scores |
| Sanskriti | `result_manager.py` | Saves results in CSV |
| Yuvraj Singh Tanwar | `analyzer.py` | Weak areas and student ranking |
| Jayesh Bundel | `visualizer.py` | Score distribution histogram |

## Features

- Interactive multiple-choice quiz with questions loaded from a JSON file
- Automatic score and percentage calculation
- Results saved to `results.csv` in append mode, so previous results are never deleted
- Topic-wise performance stored for every attempt
- Weak-topic detection (topics below 60% accuracy)
- Student ranking based on best score
- Histogram of all score percentages

## Project Structure

```
quiz-analyzer/
├── main.py              # Entry point: menu and program flow
├── question.py          # Loads questions and checks answers
├── questions.json       # Question bank (Python, DBMS, Data Structures)
├── quiz_engine.py       # Runs the quiz and calculates scores
├── result_manager.py    # Saves and loads results (results.csv)
├── analyzer.py          # Weak topics and ranking
├── visualizer.py        # Score histogram
├── sample_results.csv   # Sample data for demos
└── requirements.txt     # Dependencies
```

## Requirements

- Python 3.8 or higher
- matplotlib (only needed for the histogram)

## Installation

```
git clone <repository-link>
cd <repository-folder>
pip install -r requirements.txt
```

## How to Run

Run only `main.py`. The other files are imported by it automatically.

```
python main.py
```

On Windows, use `py main.py` if `python` is not recognized. On Mac or Linux, use `python3 main.py`.

### Menu

```
 1. Take a quiz
 2. Show weak topics
 3. Show student ranking
 4. Show score histogram
 5. Exit
```

### Demo with sample data

To see the analyzer and histogram with data already in place, copy `sample_results.csv` and rename the copy to `results.csv` before running the app. Every new quiz is then added on top of the sample records.

## How Results Are Stored

Each quiz attempt adds one row to `results.csv`:

```
name,score,total,percentage,topic_performance
Aarav,8,10,80.0,Python:3/3;DBMS:2/4;Data Structures:3/3
```

- `percentage` is `score / total x 100`, rounded to 2 decimals.
- `topic_performance` stores `topic:correct/attempted` for each topic, separated by semicolons.
- The file is opened in append mode (`"a"`), and the header is written only once, so historical records stay intact across multiple runs.

## Example Output

```
------------- RESULT -------------
Student    : Demo
Score      : 4 / 10
Calculation: 4 / 10 x 100 = 40.0%
----------------------------------
Result saved to results.csv

----- TOPIC ACCURACY -----
DBMS                45.2%  <-- WEAK
Python              74.2%
Data Structures     78.6%

Topics needing revision: DBMS
```

## Adding Your Own Questions

Open `questions.json` and add an entry in this format. The `answer` is the option number (1 to 4):

```json
{
  "question": "Which keyword defines a function in Python?",
  "options": ["func", "def", "function", "define"],
  "answer": 2,
  "topic": "Python"
}
```

## Notes

- `results.csv` and `score_histogram.png` are generated while the app runs and are ignored by Git.
- The histogram opens in a separate window and is also saved as `score_histogram.png`.
