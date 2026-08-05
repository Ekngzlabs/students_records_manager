"""
scores.py
Feature owner: record_score
Handles recording and validating a student's subject scores.
"""


def record_score(students, reg_no, subject, score):
    """
    Record a score for a given subject for an existing student.

    students: dict keyed by reg_no
    reg_no:   the student's registration number
    subject:  subject name, e.g. "Python Programming"
    score:    numeric score, expected 0-100

    Returns (success: bool, message: str)
    """
    reg_no = reg_no.strip().upper()
    subject = subject.strip().title()

    if reg_no not in students:
        return False, f"No student found with Reg. No. {reg_no}. Add the student first."

    try: # safely raises error
        score = float(score)
    except (TypeError, ValueError):
        return False, "Score must be a number."

    if not (0 <= score <= 100):
        return False, "Score must be between 0 and 100."

    students[reg_no]["scores"][subject] = score
    return True, f"Score {score} recorded for {subject} ({reg_no})."
