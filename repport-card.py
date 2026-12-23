"""Class report card: reads students' scores and prints a report with statistics."""

END_WORD = "end"
MIN_SCORE = 0
MAX_SCORE = 20
PASS_MARK = 10
NAME_WIDTH = 16


def is_valid_name(text):
    """Return True if text has only letters and spaces and is not empty."""
    return text.replace(" ", "").isalpha()


def read_score(prompt):
    """Ask until the user enters an integer from 0 to 20, then return it."""
    while True:
        text = input(prompt).strip()
        if text.isdecimal() and MIN_SCORE <= int(text) <= MAX_SCORE:
            return int(text)
        print("Invalid score. Enter a whole number from 0 to 20.")


def grade(average):
    """Return the letter grade for an average."""
    if average >= 17:
        return "A"
    if average >= 14:
        return "B"
    if average >= PASS_MARK:
        return "C"
    return "F"


def print_report(report):
    """Print the report card table."""
    print()
    print(f"{'Name':<{NAME_WIDTH}} | {'Average':>7} | Grade")
    print("-" * 33)
    print(report, end="")


def main():
    """Read students until 'end', then print the report and statistics."""
    report = ""
    count = 0
    total_sum = 0
    passed = 0
    count_a = count_b = count_c = count_f = 0
    best_name = ""
    best_avg = -1

    while True:
        name = input("Student name: ").strip()
        if name.lower() == END_WORD:
            break
        if not is_valid_name(name):
            print("Invalid name. Use letters and spaces only.")
            continue
        name = name.title()

        s1 = read_score("Score 1 (0-20): ")
        s2 = read_score("Score 2 (0-20): ")
        s3 = read_score("Score 3 (0-20): ")

        average = round((s1 + s2 + s3) / 3, 2)
        letter = grade(average)
        print(f"{name}: average = {average:.2f}, grade = {letter}")

        count += 1
        total_sum += s1 + s2 + s3
        if average >= PASS_MARK:
            passed += 1

        if letter == "A":
            count_a += 1
        elif letter == "B":
            count_b += 1
        elif letter == "C":
            count_c += 1
        else:
            count_f += 1

        if average > best_avg:
            best_avg = average
            best_name = name

        short_name = name[:NAME_WIDTH]
        report += f"{short_name:<{NAME_WIDTH}} | {average:>7.2f} | {letter}\n"

    if count == 0:
        print("No students were recorded.")
        return

    class_average = total_sum / (count * 3)

    print_report(report)
    print()
    print(f"Students: {count}")
    print(f"Class average: {class_average:.2f}")
    print(f"Best student: {best_name} ({best_avg:.2f})")
    print(f"Passed: {passed}")
    print(f"A / B / C / F: {count_a} / {count_b} / {count_c} / {count_f}")


main()