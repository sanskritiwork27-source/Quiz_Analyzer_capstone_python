"""Weak-area analysis and student ranking (Yuvraj Singh Tanwar)."""
from collections import defaultdict

from result_manager import load_results

WEAK_THRESHOLD = 60.0  # topics below this accuracy (%) are called weak


def parse_topics(text):
    """Turn "Python:2/3;DBMS:1/2" into {"Python": (2, 3), "DBMS": (1, 2)}."""
    topics = {}
    if not text:
        return topics
    for part in text.split(";"):
        name, ratio = part.split(":")
        correct, attempted = ratio.split("/")
        topics[name] = (int(correct), int(attempted))
    return topics


def topic_accuracy(results=None):
    """Overall accuracy (%) per topic across every saved attempt."""
    results = load_results() if results is None else results
    totals = defaultdict(lambda: [0, 0])
    for row in results:
        for topic, (correct, attempted) in parse_topics(row["topic_performance"]).items():
            totals[topic][0] += correct
            totals[topic][1] += attempted
    return {t: round(c / a * 100, 2) for t, (c, a) in totals.items() if a}


def weak_topics(results=None, threshold=WEAK_THRESHOLD):
    """Topics below the threshold, weakest first, as (topic, accuracy) pairs."""
    accuracy = topic_accuracy(results)
    weak = [(t, p) for t, p in accuracy.items() if p < threshold]
    return sorted(weak, key=lambda item: item[1])


def rank_students(results=None):
    """Rank students by their best percentage: [(name, best_percentage, attempts), ...]."""
    results = load_results() if results is None else results
    best = {}
    for row in results:
        key = row["name"].strip().lower()
        pct = float(row["percentage"])
        if key not in best:
            best[key] = [row["name"].strip(), pct, 0]
        best[key][1] = max(best[key][1], pct)
        best[key][2] += 1
    ranked = sorted(best.values(), key=lambda s: (-s[1], s[0].lower()))
    return [tuple(s) for s in ranked]


def show_weak_topics(results=None):
    accuracy = topic_accuracy(results)
    if not accuracy:
        print("\nNo results saved yet. Take a quiz first.")
        return
    print("\n----- TOPIC ACCURACY -----")
    for topic, pct in sorted(accuracy.items(), key=lambda item: item[1]):
        flag = "  <-- WEAK" if pct < WEAK_THRESHOLD else ""
        print(f"{topic:<18}{pct:>6.1f}%{flag}")
    weak = weak_topics(results)
    if weak:
        print("\nTopics needing revision: " + ", ".join(t for t, _ in weak))
    else:
        print(f"\nNo weak topics (all at or above {WEAK_THRESHOLD:.0f}%).")


def show_ranking(results=None):
    ranked = rank_students(results)
    if not ranked:
        print("\nNo results saved yet. Take a quiz first.")
        return
    print("\n----------- STUDENT RANKING -----------")
    print(f"{'Rank':<6}{'Name':<20}{'Best %':>8}{'Attempts':>10}")
    for rank, (name, pct, attempts) in enumerate(ranked, start=1):
        print(f"{rank:<6}{name:<20}{pct:>8.1f}{attempts:>10}")
