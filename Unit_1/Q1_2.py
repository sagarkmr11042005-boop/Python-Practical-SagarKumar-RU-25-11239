# Name: Sagar Kumar
# Roll Number: RU-25-11239
# Unit: 1
# Question Number: 1.2

import string

print("===== TEXT FORENSICS AND PASSWORD AUDITOR =====")

paragraph = input("Enter a paragraph: ")
password = input("Enter your password: ")

# Word and Sentence Count
words = paragraph.split()

sentences = paragraph.count('.') + paragraph.count('?') + paragraph.count('!')

print("\n----- TEXT ANALYSIS -----")
print("Total Words:", len(words))
print("Total Sentences:", sentences)

# Character Counting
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

print("\n----- CHARACTER BREAKDOWN -----")
print("Uppercase:", uppercase)
print("Lowercase:", lowercase)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

# Palindrome Words
palindrome = []

for word in words:
    clean_word = word.strip(string.punctuation)

    if len(clean_word) > 1 and clean_word.lower() == clean_word.lower()[::-1]:
        palindrome.append(clean_word)

print("\nPalindrome Words:", palindrome)

# Reverse Words
print("\nReversed Words:")

for word in words:
    print(word[::-1], end=" ")

# Password Checking
print("\n\n----- PASSWORD SECURITY -----")

score = 0

if len(password) >= 10:
    print("Minimum Length: Passed")
    score += 1
else:
    print("Minimum Length: Failed")

if any(ch.isupper() for ch in password) and any(ch.islower() for ch in password):
    print("Mixed Case: Passed")
    score += 1
else:
    print("Mixed Case: Failed")

if any(ch.isdigit() for ch in password):
    print("Digit: Passed")
    score += 1
else:
    print("Digit: Failed")

if any(ch in string.punctuation for ch in password):
    print("Special Symbol: Passed")
    score += 1
else:
    print("Special Symbol: Failed")

if not any(ch.isspace() for ch in password):
    print("No Spaces: Passed")
    score += 1
else:
    print("No Spaces: Failed")

print("\nPassword Strength:", score, "/5")

print("===== PROGRAM COMPLETED =====")