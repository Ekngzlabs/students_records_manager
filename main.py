"""
main.py
Student Records Manager - entry point.

Ties together the four features:
  - add_student()    (students.py)
  - record_score()   (scores.py)
  - assign_grade()   (grading.py)
  - print_report()   (report.py)

Built collaboratively on GitHub for AIT04104 Group Assignment.
"""

from students import load_students, save_students, add_student
from scores import record_score
from report import print_report, print_all_reports


MENU = """
======= WELCOME TO STUDENT RECORDS MANAGER =======
1. Add student
2. Record score
3. Print one student's report
4. Print all reports
5. Save and exit
========================================
"""


def run():
    students = load_students()

    while True:
        print(MENU)
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            reg_no = input("Reg. No.: ")
            name = input("Full name: ")
            ok, msg = add_student(students, reg_no, name)
            print(msg)

        elif choice == "2":
            reg_no = input("Reg. No.: ")
            subject = input("Subject: ")
            score = input("Score (0-100): ")
            ok, msg = record_score(students, reg_no, subject, score)
            print(msg)

        elif choice == "3":
            reg_no = input("Reg. No.: ")
            print_report(students, reg_no)

        elif choice == "4":
            print_all_reports(students)

        elif choice == "5":
            save_students(students)
            print("Data saved to students.json. Goodbye!")
            break

        else:
            print("Invalid option, please choose 1-5.")


if __name__ == "__main__":
    run()
