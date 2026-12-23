"""Student profile system: add, view, search, update and delete profiles."""
import json
from pathlib import Path

DATA_FILE = Path("students.json")
FIELDS = ("name", "age", "course", "email")


def load(path=DATA_FILE):
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def save(students, path=DATA_FILE):
    path.write_text(json.dumps(students, indent=2), encoding="utf-8")


def validate(field, value):
    value = value.strip()
    if not value:
        raise ValueError(f"{field} cannot be empty")
    if field == "age" and not (value.isdecimal() and 3 <= int(value) <= 120):
        raise ValueError("age must be a number from 3 to 120")
    if field == "email" and "@" not in value:
        raise ValueError("email must contain @")
    return value


def add(students, roll, profile):
    roll = validate("roll number", roll)
    if roll in students:
        raise ValueError("roll number already exists")
    students[roll] = {f: validate(f, profile[f]) for f in FIELDS}


def update(students, roll, changes):
    if roll not in students:
        raise ValueError("student not found")
    checked = {f: validate(f, v) for f, v in changes.items() if v.strip()}
    students[roll].update(checked)


def delete(students, roll):
    if students.pop(roll, None) is None:
        raise ValueError("student not found")


def search(students, text):
    text = text.lower()
    return {r: s for r, s in students.items()
            if text in r.lower() or text in s["name"].lower()}


def show(students):
    if not students:
        print("No students found.")
    for roll, s in students.items():
        print(f"{roll} | {s['name']} | {s['age']} | {s['course']} | {s['email']}")


def main():
    students = load()
    while True:
        print("\n1.Add 2.View 3.Search 4.Update 5.Delete 6.Exit")
        choice = input("Choose: ").strip()
        try:
            if choice == "1":
                roll = input("Roll number: ").strip()
                add(students, roll, {f: input(f"{f.title()}: ") for f in FIELDS})
            elif choice == "2":
                show(students)
                continue
            elif choice == "3":
                show(search(students, input("Name or roll number: ").strip()))
                continue
            elif choice == "4":
                roll = input("Roll number: ").strip()
                print("Press Enter to keep the current value.")
                update(students, roll, {f: input(f"{f.title()}: ") for f in FIELDS})
            elif choice == "5":
                delete(students, input("Roll number: ").strip())
            elif choice == "6":
                break
            else:
                print("Invalid choice.")
                continue
            save(students)
            print("Saved.")
        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
