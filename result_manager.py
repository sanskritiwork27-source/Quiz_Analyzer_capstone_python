import csv
import os

RESULTS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results.csv")
COLUMNS = ["name", "score", "total", "percentage", "topic_performance"]


def calculate_percentage(score, total):
    """Return score as a percentage of total, rounded to 2 decimals."""
    if total == 0:
        return 0.0
    return round(score / total * 100, 2)


def format_topics(topic_results):
    """Turn {"Python": [2, 3], "DBMS": [1, 2]} into "Python:2/3;DBMS:1/2"."""
    parts = []
    for topic, (correct, attempted) in topic_results.items():
        parts.append(f"{topic}:{correct}/{attempted}")
    return ";".join(parts)


def save_result(name, score, total, topic_results, filename=RESULTS_FILE):
    """Append one quiz result to the CSV file. Old results are never deleted."""
    needs_header = not os.path.exists(filename) or os.path.getsize(filename) == 0

    row = {
        "name": name,
        "score": score,
        "total": total,
        "percentage": calculate_percentage(score, total),
        "topic_performance": format_topics(topic_results),
    }

    # "a" = append mode: new rows are added at the end of the file
    with open(filename, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=COLUMNS)
        if needs_header:
            writer.writeheader()
        writer.writerow(row)


def load_results(filename=RESULTS_FILE):
    """Read all saved results back as a list of dictionaries."""
    if not os.path.exists(filename):
        return []
    with open(filename, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


if __name__ == "__main__":
    demo_file = "test_results.csv"

    save_result("Test Student", 3, 5, {"Python": [2, 3], "DBMS": [1, 2]},
                filename=demo_file)
    save_result("Second Student", 4, 5, {"Python": [3, 3], "DBMS": [1, 2]},
                filename=demo_file)

    print(f"All results in {demo_file}:")
    for row in load_results(demo_file):
        print(row)
