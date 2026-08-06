"""
students.py
Feature owner: Add_student
Handles creation of student records and JSON persistence.
"""

import json
import os
import re

DATA_FILE = "students.json"
# Expected format: ABC/1234/2025  (institute code / number / year)
REG_NO_PATTERN = re.compile(r"^[A-Z]{2,5}/\d{3,5}/\d{4}$")


def load_students(path=DATA_FILE):
    """Load the students dictionary from disk. Returns {} if no file exists yet."""
    if not os.path.exists(path):
        return {}
    with open(path, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return {}


def save_students(students, path=DATA_FILE):
    """Persist the students dictionary to disk as JSON."""
    with open(path, "w", encoding="utf-8") as f:
        json.dump(students, f, indent=4)

def is_valid_reg_no(reg_no):
    """Return True if reg_no matches the expected format, e.g. BIT/0012/2025."""
    return bool(REG_NO_PATTERN.match(reg_no))       


def add_student(students, reg_no, name):
    """
    Add a new student to the records.

    students: dict keyed by reg_no
    reg_no:   unique registration number (string)
    name:     full name of the student

    Returns (success: bool, message: str)
    """
    reg_no = reg_no.strip().upper()
    name = name.strip()

    if not reg_no or not name:
        return False, "Registration number and name cannot be empty."

     if not is_valid_reg_no(reg_no):
        return False, (
            "Invalid Reg. No. format. Expected something like BIT/0012/2025 "
            "(institute code / number / year)."
        )

    if reg_no in students:
        return False, f"A student with Reg. No. {reg_no} already exists."

    students[reg_no] = {
        "name": name,
        "scores": {}   # subject -> score, filled in by record_score()
    }
    return True, f"Student '{name}' ({reg_no}) added successfully."
