from typing import List

# =============================
# Task 1 — Week 1
# =============================
def task1_greeting() -> None:
    name = input("Enter your name: ").strip() or "there"
    print(f"Hello, {name}!")

# =============================
# Task 2 — Week 2
# =============================
def task2_age_classifier() -> None:
    while True:
        try:
            age = int(input("Enter your age in years: ").strip())
            if age < 0:
                print("Please enter a non-negative integer.")
                continue
            if age > 150:
                confirm = input(f"{age} seems unusually high. Press 'y' to accept, anything else to re-enter: ").lower()
                if confirm != "y":
                    continue
            break
        except ValueError:
            print("Invalid input. Please enter a whole number.")
    if age >= 18:
        print("You are an adult (18 or older).")
    else:
        print("You are a minor (under 18).")

# =============================
# Task 3 — Week 3
# =============================
def task3_list_sum_first_three() -> None:
    while True:
        raw = input("Enter five numbers (space or comma separated): ").strip()
        for sep in [",", " "]:
            raw = raw.replace(sep, " ")
        parts = [p for p in raw.split(" ") if p]
        try:
            nums = [float(p) for p in parts]
        except ValueError:
            print("Invalid entry. Try again.")
            continue
        if len(nums) != 5:
            print("Please enter exactly 5 numbers.")
            continue
        break
    total = sum(nums[:3])
    print(f"List: {nums}")
    print(f"Sum of the first three numbers {nums[:3]} = {total}")

# =============================
# Task 4 — Week 4
# =============================
def task4_multiplication_table() -> None:
    while True:
        try:
            n = int(input("Enter an integer to see its multiplication table: "))
            break
        except ValueError:
            print("Invalid input. Please enter a whole number.")
    print(f"Multiplication table for {n} (1 to 10):")
    for i in range(1, 11):
        print(f"{n} x {i} = {n * i}")

# =============================
# Task 5 — Week 5
# =============================
def max_in_list(numbers: List[float]) -> float:
    if not numbers:
        raise ValueError("List is empty")
    current_max = numbers[0]
    for value in numbers[1:]:
        if value > current_max:
            current_max = value
    return current_max

def task5_max_function() -> None:
    raw = input("Enter numbers (space or comma separated): ").strip()
    for sep in [",", " "]:
        raw = raw.replace(sep, " ")
    parts = [p for p in raw.split(" ") if p]
    try:
        nums = [float(p) for p in parts]
    except ValueError:
        print("Invalid entry.")
        return
    if not nums:
        print("No numbers provided.")
        return
    print(f"The maximum value in {nums} is {max_in_list(nums)}")

# =============================
# Task 6 — Week 7
# =============================
def task6_count_vowels() -> None:
    sentence = input("Enter a sentence: ")
    vowels = set("aeiouAEIOU")
    count = sum(1 for ch in sentence if ch in vowels)
    print(f"Number of vowels (a, e, i, o, u) in your sentence: {count}")

# =============================
# Menu / Driver
# =============================
def main() -> None:
    actions = {
        "1": task1_greeting,
        "2": task2_age_classifier,
        "3": task3_list_sum_first_three,
        "4": task4_multiplication_table,
        "5": task5_max_function,
        "6": task6_count_vowels,
    }
    while True:
        print("\n=== Python Assessment Menu ===")
        print("1) Week 1 – Greeting")
        print("2) Week 2 – Age Classifier")
        print("3) Week 3 – List Sum (first three)")
        print("4) Week 4 – Multiplication Table (1–10)")
        print("5) Week 5 – Max Function")
        print("6) Week 7 – Vowel Counter")
        print("Q) Quit")
        choice = input("Select a task (1–6) or Q to quit: ").strip().lower()
        if choice in ("q", "quit", "exit"):
            print("Goodbye!")
            break
        action = actions.get(choice)
        if action is None:
            print("Invalid selection.")
            continue
        try:
            print()
            action()
        except Exception as exc:
            print(f"An unexpected error occurred: {exc}")

if __name__ == "__main__":
    main()
