 
# Q1.2 - Text Forensics and Password Policy Auditor

print("===== TEXT FORENSICS & PASSWORD AUDITOR =====")

# Taking paragraph and password as input
paragraph = input("\nEnter a paragraph: ")
password = input("Enter a candidate password: ")

# 1. Word and sentence count
words = paragraph.split()
sentences = paragraph.count(".") + paragraph.count("!") + paragraph.count("?")

print("\n----- TEXT ANALYSIS -----")
print("Total words:", len(words))
print("Total sentences:", sentences)

# 2. Character analysis
uppercase = 0
lowercase = 0
digits = 0
special = 0
spaces = 0

for ch in paragraph:
    if ch.isupper():
        uppercase += 1
    elif ch.islower():
        lowercase += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

print("Uppercase letters:", uppercase)
print("Lowercase letters:", lowercase)
print("Digits:", digits)
print("Special characters:", special)
print("Spaces:", spaces)

# 3. Find palindrome words
print("\n----- PALINDROME WORDS -----")

palindrome_words = []

for word in words:
    clean_word = word.strip(".,!?;:").lower()

    if len(clean_word) > 1 and clean_word == clean_word[::-1]:
        palindrome_words.append(clean_word)

if palindrome_words:
    print("Palindrome words:", palindrome_words)
else:
    print("No palindrome words found.")

# 4. Reverse each word
print("\n----- REVERSED WORDS -----")

reversed_words = []

for word in words:
    reversed_words.append(word[::-1])

print(" ".join(reversed_words))

# 5. Mask email and phone number in preview
print("\n----- MASKED TEXT PREVIEW -----")

masked_text = paragraph

import re

# Mask email addresses
masked_text = re.sub(
    r'[\w.-]+@[\w.-]+\.\w+',
    '[EMAIL HIDDEN]',
    masked_text
)

# Mask phone numbers containing at least 10 digits
masked_text = re.sub(
    r'\b\d{10,}\b',
    '[PHONE HIDDEN]',
    masked_text
)

print(masked_text)

# 6. Password policy auditor
print("\n----- PASSWORD AUDIT -----")

rules_passed = 0

rule1 = len(password) >= 10
rule2 = any(ch.isupper() for ch in password) and any(ch.islower() for ch in password)
rule3 = any(ch.isdigit() for ch in password)
rule4 = any(not ch.isalnum() and not ch.isspace() for ch in password)
rule5 = not any(ch.isspace() for ch in password)

rules = [
    ("At least 10 characters", rule1),
    ("Contains uppercase and lowercase letters", rule2),
    ("Contains at least one digit", rule3),
    ("Contains at least one special symbol", rule4),
    ("Does not contain spaces", rule5)
]

for description, passed in rules:
    if passed:
        print("[PASS]", description)
        rules_passed += 1
    else:
        print("[FAIL]", description)

print("\nPassword Score:", rules_passed, "/ 5")

if rules_passed == 5:
    print("Password Strength: Strong")
elif rules_passed >= 3:
    print("Password Strength: Medium")
else:
    print("Password Strength: Weak")

print("\n===== ANALYSIS COMPLETED =====")
