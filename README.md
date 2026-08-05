# Student Records Manager

A small Python command-line application built for a community training centre
to manage student records: adding students, recording subject scores, and
generating grade reports.

Developed collaboratively on GitHub as the AIT04104 Group Assignment.

## Features

| Feature | Module | Description |
|---|---|---|
| Add Student | `students.py` | Register a new student with a unique Reg. No. and name |
| Record Score | `scores.py` | Record a subject score (0-100) for an existing student |
| Assign Grade | `grading.py` | Convert numeric scores into letter grades (A-F) |
| Print Report | `report.py` | Print a formatted report card, per student or for all students |

## Project structure

```
student_records_manager/
├── main.py           # menu-driven entry point
├── students.py        # add_student()
├── scores.py           # record_score()
├── grading.py          # assign_grade(), average_score(), overall_grade()
├── report.py            # print_report(), print_all_reports()
├── tests/
│   └── test_all.py     # unit tests for all four features
├── students.json        # created automatically on first save (not committed)
├── CHANGELOG.md
└── README.md
```

## How to run it

Requires Python 3.8 or later. No external libraries needed.

```bash
git clone <repository-url>
cd student_records_manager
python3 main.py
```

Follow the on-screen menu to add students, record scores, and print reports.
Data is saved to `students.json` when you choose option 5 (Save and exit).

### Running the tests

```bash
python3 tests/test_all.py
# or, if pytest is installed:
python -m pytest tests/
```

## Grading scale

| Range | Grade |
|---|---|
| 75 - 100 | A |
| 65 - 74.99 | B |
| 50 - 64.99 | C |
| 40 - 49.99 | D |
| 0 - 39.99 | F |

## Team members

| Name | Reg. No. | Feature owned |
|---|---|---|
| [Member 1 name] | [Reg No.] | Add Student (`students.py`) |
| [Member 2 name] | [Reg No.] | Record Score (`scores.py`) |
| [Member 3 name] | [Reg No.] | Assign Grade (`grading.py`) |
| [Member 4 name] | [Reg No.] | Print Report (`report.py`) |

## Branching & contribution workflow

Each feature was developed on its own branch (`feature/add-student`,
`feature/record-score`, `feature/assign-grade`, `feature/print-report`) and
merged into `main` via a reviewed Pull Request. See `CHANGELOG.md` for a
dated record of contributions and the group report for details of the merge
conflict encountered and how it was resolved.

## License

Educational project - Baobab Institute of Tanzania, AIT04104.
