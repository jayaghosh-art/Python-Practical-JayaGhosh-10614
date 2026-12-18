# Name: Jaya Ghosh
# Roll No: 10614
# Unit: 1
# Question: 1.3
# Immutable Student Gradebook Analytics


def get_grade(pct):
    if pct >= 80:
        return "A"
    elif pct >= 65:
        return "B"
    elif pct >= 50:
        return "C"
    elif pct >= 40:
        return "D"
    else:
        return "F"


def get_pct(record):
    return record[4]


def read_marks(subject_no):
    while True:
        try:
            m = float(input(f"  Marks in Subject {subject_no} (0-100): "))
            if 0 <= m <= 100:
                return m
            print("  Marks must be between 0 and 100.")
        except ValueError:
            print("  Please enter a valid number.")


# ---------- Input ----------
while True:
    try:
        n = int(input("Enter number of students: "))
        if n > 0:
            break
        print("Enter a number greater than 0.")
    except ValueError:
        print("Please enter a valid integer.")

students = ()  # tuple of tuples: (roll_no, name, (m1, m2, m3, m4))
for i in range(n):
    print(f"\nStudent {i + 1}")
    roll = input("  Roll No: ")
    name = input("  Name: ")
    m1 = read_marks(1)
    m2 = read_marks(2)
    m3 = read_marks(3)
    m4 = read_marks(4)
    students += ((roll, name, (m1, m2, m3, m4)),)

# ---------- Processing ----------
results = ()  # (roll, name, marks, total, percentage, grade)
passed_all = 0
for roll, name, (m1, m2, m3, m4) in students:  # tuple unpacking
    total = m1 + m2 + m3 + m4
    pct = total / 4
    grade = get_grade(pct)
    if m1 >= 40 and m2 >= 40 and m3 >= 40 and m4 >= 40:
        passed_all += 1
    results += ((roll, name, (m1, m2, m3, m4), total, pct, grade),)

# ---------- Output ----------
print("\n" + "=" * 70)
print(f"{'Roll':<8}{'Name':<15}{'Total':>8}{'Percent':>10}{'Grade':>8}")
print("=" * 70)
for roll, name, marks, total, pct, grade in results:
    print(f"{roll:<8}{name:<15}{total:>8.1f}{pct:>9.2f}%{grade:>8}")
print("=" * 70)

ranked = sorted(results, key=get_pct, reverse=True)
topper = ranked[0]
lowest = ranked[-1]
print(f"\nClass Topper  : {topper[1]} ({topper[4]:.2f}%)")
print(f"Lowest Scorer : {lowest[1]} ({lowest[4]:.2f}%)")

print("\nSubject-wise averages:")
for sub in range(4):
    total_sub = 0
    for record in results:
        total_sub += record[2][sub]
    print(f"  Subject {sub + 1}: {total_sub / n:.2f}")

print(f"\nStudents passing all subjects (>= 40 each): {passed_all}")

ranked_names = tuple(r[1] for r in ranked)
print("\nRanked names (by percentage):", ranked_names)