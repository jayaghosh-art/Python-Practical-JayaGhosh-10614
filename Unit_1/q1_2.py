# Name: Jaya Ghosh
# Roll No: 10614
# Unit: 1
# Question: 1.2
# Text Forensics & Password Policy Auditor


def char_breakdown(text):
    upper = lower = digits = special = spaces = 0
    for ch in text:
        if ch.isupper():
            upper += 1
        elif ch.islower():
            lower += 1
        elif ch.isdigit():
            digits += 1
        elif ch.isspace():
            spaces += 1
        else:
            special += 1
    return upper, lower, digits, special, spaces


def count_sentences(text):
    temp = text.replace("!", ".").replace("?", ".")
    parts = temp.split(".")
    count = 0
    for p in parts:
        if p.strip() != "":
            count += 1
    return count


def mask_email(email):
    if "@" not in email:
        return "Invalid email"
    name, domain = email.split("@", 1)
    if name == "":
        return "Invalid email"
    if len(name) > 2:
        masked = name[0] + "*" * (len(name) - 2) + name[-1]
    else:
        masked = name[0] + "*" * (len(name) - 1)
    return masked + "@" + domain


def mask_phone(phone):
    if len(phone) < 4:
        return "Invalid phone"
    return "*" * (len(phone) - 4) + phone[-4:]


def check_password(pwd):
    rules = [
        ("Length >= 10", len(pwd) >= 10),
        ("Has uppercase and lowercase", any(c.isupper() for c in pwd) and any(c.islower() for c in pwd)),
        ("Has a digit", any(c.isdigit() for c in pwd)),
        ("Has a symbol", any(not c.isalnum() and not c.isspace() for c in pwd)),
        ("No spaces", " " not in pwd),
    ]
    score = 0
    for rule, passed in rules:
        status = "PASS" if passed else "FAIL"
        print(f"  [{status}] {rule}")
        if passed:
            score += 1
    return score


# ---------- Main ----------
paragraph = input("Enter a paragraph: ")
email = input("Enter your email: ")
phone = input("Enter your phone number: ")
password = input("Enter a candidate password: ")

print("\n========== TEXT REPORT ==========")
words = paragraph.split()
print("Word count     :", len(words))
print("Sentence count :", count_sentences(paragraph))

u, l, d, s, sp = char_breakdown(paragraph)
print("\nCharacter breakdown:")
print("  Uppercase :", u)
print("  Lowercase :", l)
print("  Digits    :", d)
print("  Special   :", s)
print("  Spaces    :", sp)

palindromes = []
reversed_words = []
for w in words:
    clean = w.strip(".,!?;:\"'()").lower()
    if len(clean) > 1 and clean == clean[::-1]:
        palindromes.append(clean)
    reversed_words.append(w[::-1])

print("\nPalindrome words :", palindromes if palindromes else "None")
print("Reversed words   :", " ".join(reversed_words))

print("\n========== MASKED PREVIEW ==========")
print("Email :", mask_email(email))
print("Phone :", mask_phone(phone))

print("\n========== PASSWORD AUDIT ==========")
score = check_password(password)
print(f"Strength score: {score}/5")
if score == 5:
    print("Verdict: Strong")
elif score >= 3:
    print("Verdict: Medium")
else:
    print("Verdict: Weak")