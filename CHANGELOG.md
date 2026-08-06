# Changelog

All notable changes to the Student Records Manager are recorded here,
in reverse chronological order. Each entry must show the date, the
contributor, and what changed - this must match the Git commit history.

## [Unreleased]

## 2026-08-06- Member 1 & Member 2
- Deliberately created a merge conflict to satisfy assignment
  requirement (c): both `fix/menu-wording-a` and `fix/menu-wording-b`
  branched from `main` before either merged, and both edited the same
  line of the `MENU` header string in `main.py`.
- `fix/menu-wording-a` merged first with no conflict.
- `fix/menu-wording-b` PR then showed a conflict on the `MENU` header
  line when compared against the updated `main`.
- Resolved by running `git pull origin main` on `fix/menu-wording-b`,
  manually editing the `<<<<<<<` / `=======` / `>>>>>>>` block in
  `main.py` to combine both wording changes into one final header,
  removing the conflict markers, committing, and pushing.
- Both Pull Requests merged into `main` successfully.



## 2026-08-06 - Member 3 
- Implemented `assign_grade()` and grading scale in `grading.py`
- Added `average_score()` and `overall_grade()` helper functions
- Opened Pull Request #3, reviewed by [Member 1 name]

## 2026-08-0X - Member 2 
- Implemented `record_score()` with input validation (range check, numeric check)
- Added unit tests for `record_score()`
- Opened Pull Request #2, reviewed by [Member 4 name]

## 2026-08-0X - Member 1 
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
