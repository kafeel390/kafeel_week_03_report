# ============================================================
#  PART A: SESSION EXERCISES (from the slides)
# ============================================================

# ------------------------------------------------------------
# Exercise 1: Predict the output
# ------------------------------------------------------------

# 1) Key "b" maps to value 2
# Prediction: 2
d = {"a": 1, "b": 2}
print(d["b"])

# 2) Key "z" is missing, so .get("z", 0) returns default 0
# Prediction: 0
d = {"a": 1}
print(d.get("z", 0))

# 3) Reassigning an existing key updates its value in place
# Prediction: {'x': 9}
d = {"x": 5}
d["x"] = 9
print(d)

# 4) Duplicate key "a" overwrites earlier value, leaving 1 key
# Prediction: 1
print(len({"a": 1, "a": 2}))

# 5) Sets deduplicate elements, leaving {1, 2, 3} -> length 3
# Prediction: 3
print(len({1, 2, 2, 3}))

# 6) Set union {1, 2} | {2, 3} -> {1, 2, 3}, sorted -> [1, 2, 3]
# Prediction: [1, 2, 3]
print(sorted({1, 2} | {2, 3}))


# ------------------------------------------------------------
# Exercise 2: Find and fix 4 bugs
# ------------------------------------------------------------

marks = {"Ali": 72, "Sara": 95}
print(marks["Ali"])  # Bug 1 (KeyError): dictionary keys are case-sensitive ("Ali", not "ali")
marks["Omar"] = 64  # Bug 2 (AttributeError): dicts do not have .append(); assign directly by key

for name, m in marks.items():  # Bug 3 (ValueError): iterating over dict alone yields keys, not (key, value) pairs
    print(name, m)

seen = set()  # Bug 4 (AttributeError): {} creates an empty dict, not a set; use set()
seen.add(5)


# ------------------------------------------------------------
# Exercise 3: Word frequency counter
# ------------------------------------------------------------

sentence = input("Sentence: ")
words = sentence.lower().split()

word_counts = {}
for word in words:
    word_counts[word] = word_counts.get(word, 0) + 1

for word, count in word_counts.items():
    print(f"{word}: {count}")

unique_words = set(words)
print(f"Unique words: {len(unique_words)}")

# Bonus: most common word
most_common_word = max(word_counts, key=word_counts.get)
print(f"Most common word: {most_common_word} ({word_counts[most_common_word]})")


# ============================================================
#  PART B: TASKS
# ============================================================

# ------------------------------------------------------------
# Task 1: Student dictionary
# ------------------------------------------------------------

# 1. Make a dictionary of 5 students and their marks
student_marks = {
    "Ali": 72,
    "Sara": 95,
    "Bilal": 81,
    "Hina": 68,
    "Usman": 77,
}

# 2. Add a 6th student
student_marks["Zainab"] = 88

# 3. Update one student's marks
student_marks["Hina"] = 74

# 4. Delete one student
student_marks.pop("Usman")

# 5. Print every student and marks using .items()
for student, score in student_marks.items():
    print(f"{student}: {score}")

# 6. Print the topper (name and marks) and the class average
topper_name = max(student_marks, key=student_marks.get)
topper_marks = student_marks[topper_name]
average_marks = sum(student_marks.values()) / len(student_marks)

print(f"Topper: {topper_name} ({topper_marks})")
print(f"Average: {average_marks:.2f}")


# ------------------------------------------------------------
# Task 2: Predict the output
# ------------------------------------------------------------

# 1) dict.keys() returns key view; list() converts it to ['a', 'b']
# Prediction: ['a', 'b']
d = {"a": 1, "b": 2}
print(list(d.keys()))

# 2) "b" is absent so .get("b", 0) returns 0, + 1 stores 1 under "b"
# Prediction: {'a': 1, 'b': 1}
d = {"a": 1}
d["b"] = d.get("b", 0) + 1
print(d)

# 3) `in` on a dict checks keys ("a" is True), not values (1 is False)
# Prediction: True False
print("a" in {"a": 1, "b": 2}, 1 in {"a": 1, "b": 2})

# 4) Set keeps unique items {3, 1, 2}; adding existing 1 changes nothing -> length 3
# Prediction: 3
s = {3, 1, 3, 2}
s.add(1)
print(len(s))

# 5) Set intersection {1, 2, 3} & {2, 3, 4} -> {2, 3}, sorted -> [2, 3]
# Prediction: [2, 3]
print(sorted({1, 2, 3} & {2, 3, 4}))

# 6) Access "marks" list (index 1 of "marks" is 80)
# Prediction: 80
student = {"name": "Ali", "marks": [72, 80]}
print(student["marks"][1])


# ------------------------------------------------------------
# Task 3: Find and fix the bugs
# ------------------------------------------------------------

fruits = ["apple", "mango", "apple", "kiwi"]
count = {}
for f in fruits:
    count[f] = count.get(f, 0) + 1  # Bug 1 (KeyError): count[f] failed on first sight; use .get(f, 0)

for fruit, n in count.items():  # Bug 2 (AttributeError): method name is .items(), not .item()
    print(fruit, n)

unique = set(fruits)
# Bug 3 (TypeError): sets are unordered and do not support indexing like unique[0]
print(sorted(unique)[0])
print(sorted(unique))  # Bug 4 (SyntaxError): missing closing parenthesis ')' on print()


# ------------------------------------------------------------
# Task 4: Phone book
# ------------------------------------------------------------

phone_book = {}

while True:
    print("\n1) Add  2) Search  3) Delete  4) Show  5) Quit")
    choice = input("Choose: ").strip()

    if choice == "1":
        contact_name = input("Name: ").strip()
        contact_number = input("Number: ").strip()
        phone_book[contact_name] = contact_number
    elif choice == "2":
        contact_name = input("Name: ").strip()
        print(phone_book.get(contact_name, "Not found"))
    elif choice == "3":
        contact_name = input("Name: ").strip()
        if contact_name in phone_book:
            del phone_book[contact_name]
            print("Deleted.")
        else:
            print("Not found")
    elif choice == "4":
        for contact_name, contact_number in phone_book.items():
            print(f"{contact_name}: {contact_number}")
    elif choice == "5":
        break
    else:
        print("Invalid choice")


# ------------------------------------------------------------
# Task 5: Your field
# ------------------------------------------------------------
# Option C (Public Policy / E-Governance):
# Track citizen service application counts by district in a dictionary
# and compare active service categories across two portals using sets.

district_applications = {
    "Lahore": 145,
    "Multan": 82,
    "Rawalpindi": 96,
}

for district, apps in district_applications.items():
    print(f"{district}: {apps} applications")

portal_a_services = {"birth_cert", "domicile", "tax_filing", "land_record"}
portal_b_services = {"domicile", "tax_filing", "business_reg"}

common_services = portal_a_services & portal_b_services
all_services = portal_a_services | portal_b_services

print(f"Common services: {sorted(common_services)}")
print(f"Total unique services across both portals: {len(all_services)}")