# Git & GitHub Workflow - Step by Step

This is the exact sequence the group should follow. Run these commands on
each member's own machine, logged in as their own GitHub account, so commits
are attributed correctly.

## 1. One member creates and shares the repo

```bash
# On GitHub.com: New Repository -> student_records_manager -> Public
# Settings -> Collaborators -> add every other member's GitHub username
```

Everyone else clones it:

```bash
git clone https://github.com/<owner>/student_records_manager.git
cd student_records_manager
```

## 2. Each member creates their own feature branch

```bash
git checkout -b feature/add-student      # Member 1
git checkout -b feature/record-score     # Member 2
git checkout -b feature/assign-grade     # Member 3
git checkout -b feature/print-report     # Member 4
```

Work on your assigned file only, commit with a clear message:

```bash
git add students.py
git commit -m "Implement add_student() with duplicate Reg No validation"
git push origin feature/add-student
```

## 3. Open a Pull Request

On GitHub: Pull Requests -> New Pull Request -> base `main`, compare
`feature/add-student`. Assign a teammate as reviewer. The reviewer leaves at
least one comment before approving and merging.

Repeat for every feature branch, **merging one at a time** (this is what
makes the conflict in step 4 happen naturally).

## 4. Deliberately create the merge conflict

Because `main.py` imports and calls every feature, more than one branch
needs to edit it. Do this on purpose:

1. Member 1 merges `feature/add-student` first - this adds the `import
   students` line and the "Add student" menu option to `main.py` on `main`.
2. Member 4, working on `feature/print-report`, branched **before** that
   merge, so their local `main.py` doesn't have Member 1's changes yet. They
   also add an `import` line and a menu option in the same part of the file.
3. When Member 4 opens their PR, GitHub shows:
   `This branch has conflicts that must be resolved`

## 5. Resolve it

```bash
git checkout feature/print-report
git fetch origin
git merge origin/main
```

Git marks the conflicting section in `main.py`:

```python
<<<<<<< HEAD
from report import print_report, print_all_reports
=======
from students import load_students, save_students, add_student
>>>>>>> origin/main
```

Manually edit the file to keep **both** imports (they are not actually
mutually exclusive), remove the `<<<<<<<`, `=======`, `>>>>>>>` markers,
then:

```bash
git add main.py
git commit -m "Resolve merge conflict: combine imports from add-student and print-report branches in main.py"
git push origin feature/print-report
```

The Pull Request now shows "no conflicts" and can be merged.

## 6. Screenshots to capture for the report

- The conflict warning on the Pull Request page
- The `<<<<<<<` markers in your editor before resolving
- The commit message resolving the conflict
- The final merged Pull Request (green "Merged" label)
- `git log --oneline --graph --all` showing all branches merging into `main`
