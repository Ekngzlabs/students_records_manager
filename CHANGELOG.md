# Changelog

All notable changes to the Student Records Manager are recorded here,
in reverse chronological order. Each entry must show the date, the
contributor, and what changed - this must match the Git commit history.

## [Unreleased]

## 2026-08-0X - [Member 4 name]
- Resolved merge conflict between `feature/print-report` and `main`
  (both branches modified the menu integration in `main.py`)
- Merged `feature/print-report` into `main` via reviewed Pull Request

## 2026-08-0X - [Member 3 name]
- Implemented `assign_grade()` and grading scale in `grading.py`
- Added `average_score()` and `overall_grade()` helper functions
- Opened Pull Request #3, reviewed by [Member 1 name]

## 2026-08-0X - [Member 2 name]
- Implemented `record_score()` with input validation (range check, numeric check)
- Added unit tests for `record_score()`
- Opened Pull Request #2, reviewed by [Member 4 name]

## 2026-08-0X - [Member 1 name]
- Initialized repository structure
- Implemented `add_student()` with duplicate Reg. No. validation
- Added `students.json` persistence (`load_students()`, `save_students()`)
- Wrote initial README.md
- Opened Pull Request #1, reviewed by [Member 2 name]

---
**Note to the group:** replace the placeholder names/dates above with the
real dates from `git log`, and add a new entry every time a Pull Request is
merged into `main`. Run `git log --pretty=format:"%ad - %an - %s" --date=short`
to pull the exact list.
