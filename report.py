"""
report.py
Feature owner: print_report
Formats and prints/returns a student's full report.
"""

from grading import assign_grade, average_score, overall_grade


def print_report(students, reg_no):
    """
    Build and print a formatted report card for one student.
    Returns the report as a string (useful for testing / saving to file).
    """
    reg_no = reg_no.strip().upper()

    if reg_no not in students:
        message = f"No student found with Reg. No. {reg_no}."
        print(message)
        return message

    student = students[reg_no]
    lines = []
    lines.append("=" * 40)
    lines.append(f"STUDENT REPORT - {student['name']} ({reg_no})")
    lines.append("=" * 40)

    if not student["scores"]:
        lines.append("No scores recorded yet.")
    else:
        lines.append(f"{'Subject':<25}{'Score':<10}{'Grade'}")
        lines.append("-" * 40)
        for subject, score in student["scores"].items():
            lines.append(f"{subject:<25}{score:<10}{assign_grade(score)}")
        lines.append("-" * 40)
        lines.append(f"Average Score: {average_score(student['scores']):.2f}")
        lines.append(f"Overall Grade: {overall_grade(student['scores'])}")

    lines.append("=" * 40)
    report_text = "\n".join(lines)
    print(report_text)
    return report_text


def print_all_reports(students): # for overall students combined report
    """Print report cards for every student currently on record."""
    if not students:
        print("No students on record yet.")
        return
    for reg_no in students:
        print_report(students, reg_no)
        print()
