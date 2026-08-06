"""
grading.py
Feature owner: assign_grade
Converts numeric scores into letter grades using a fixed grading scale.
"""

# NACTVET-style grading scale used across the centre's courses
GRADE_SCALE = [
    (75, 100, "A"),
    (65, 74.99, "B"),
    (50, 64.99, "C"),
    (40, 49.99, "D"),
    (0, 39.99, "F"),
]


def assign_grade(score):
    """
    Return the letter grade for a single numeric score.
    Raises ValueError if score is outside 0-100.
    """
    if not (0 <= score <= 100):
        raise ValueError("Score must be between 0 and 100.")

    for low, high, grade in GRADE_SCALE:
        if low <= score <= high:
            return grade
    return "F"  # fallback, should not be reached


def average_score(scores: dict):
    """Return the average of a student's recorded scores, or 0.0 if none."""
    if not scores:
        return 0.0
    return sum(scores.values()) / len(scores) # formula for true division


def overall_grade(scores: dict):
    """Return the letter grade based on the average of all subject scores."""
    return assign_grade(average_score(scores))
