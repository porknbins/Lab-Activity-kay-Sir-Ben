import math
import re
from collections import Counter

# Task 2.1: Coordinate System with Tuples

def calculate_distance(p1: tuple[float, float], p2: tuple[float, float]) -> float:
    """Calculates the Euclidean distance between two points."""
    return math.sqrt((p2[0] - p1[0])**2 + (p2[1] - p1[1])**2)

def find_midpoint(p1: tuple[float, float], p2: tuple[float, float]) -> tuple[float, float]:
    """Finds the midpoint between two points."""
    return ((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2)

def coordinate_system_demo_compact():
    """Demonstrates tuple-based coordinate calculations and immutability concisely."""
    print("--- Task 2.1: Coordinate System with Tuples (Compact) ---")
    p_a, p_b, p_c = (1, 2), (4, 6), (-2, 5)

    print(f"Points: A={p_a}, B={p_b}, C={p_c}")
    print(f"Distance (A, B): {calculate_distance(p_a, p_b):.2f}")
    print(f"Midpoint (A, B): {find_midpoint(p_a, p_b)}")

    print("\nTuples are immutable; trying to change p_a[0] will fail:")
    try:
        p_a[0] = 10
    except TypeError as e:
        print(f"Error: {e}")

# Task 2.2: Unique Word Counter with Sets

def unique_word_counter_demo_compact():
    """Analyzes text to find and count unique words using a set concisely."""
    print("\n--- Task 2.2: Unique Word Counter with Sets (Compact) ---")
    text = "Python is a programming language. Python is easy to learn. Python is powerful."
    print(f"Original Text: \"{text}\"")

    # Use a list comprehension for a cleaner, single-line cleaning and splitting
    words = [word for word in re.sub(r'[^\w\s]', '', text).lower().split()]
    
    unique_words = set(words)
    word_counts = Counter(words)

    print(f"Total words: {len(words)}")
    print(f"Unique words: {len(unique_words)}")
    print(f"Set of unique words: {unique_words}")
    print(f"Top 3 most common words: {word_counts.most_common(3)}")

# Main execution block
if __name__ == "__main__":
    coordinate_system_demo_compact()
    unique_word_counter_demo_compact()
