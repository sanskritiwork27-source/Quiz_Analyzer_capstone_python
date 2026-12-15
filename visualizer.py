"""Score distribution histogram (Jayesh Bundel)."""
import os

from result_manager import load_results

HISTOGRAM_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "score_histogram.png")


def plot_histogram(results=None, save_path=HISTOGRAM_FILE, show=True):
    """Plot the distribution of all saved percentages and save it as an image."""
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib is required. Install it with: pip install matplotlib")
        return

    results = load_results() if results is None else results
    percentages = [float(row["percentage"]) for row in results]
    if not percentages:
        print("\nNo results saved yet. Take a quiz first.")
        return

    plt.figure(figsize=(8, 5))
    plt.hist(percentages, bins=range(0, 110, 10), edgecolor="black", color="#4C78A8")
    plt.title("Score Distribution of All Quiz Attempts")
    plt.xlabel("Score (%)")
    plt.ylabel("Number of attempts")
    plt.xticks(range(0, 101, 10))
    plt.yticks(range(0, len(percentages) + 1))
    plt.tight_layout()
    plt.savefig(save_path, dpi=150)
    print(f"\nHistogram saved as: {save_path}")
    if show:
        plt.show()
    plt.close()
