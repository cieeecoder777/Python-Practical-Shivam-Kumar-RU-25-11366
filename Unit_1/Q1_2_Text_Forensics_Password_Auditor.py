# Name: Shivam Kumar
# Roll Number: RU-25-11366
# Unit: 1
# Question Number: 1.2

text = input("Enter a paragraph: ")
password = input("Enter candidate password: ")

words = text.split()
sentences = [s for s in text.replace("!", ".").replace("?", ".").split(".") if s.strip()]
upper = sum(c.isupper() for c in text)
lower = sum(c.islower() for c in text)
digits = sum(c.isdigit() for c in text)
spaces = text.count(" ")
special = sum(not c.isalnum() and not c.isspace() for c in text)

print("\nTEXT REPORT")
print("Words:", len(words), "Sentences:", len(sentences))
print("Uppercase:", upper, "Lowercase:", lower, "Digits:", digits)
print("Special symbols:", special, "Spaces:", spaces)
print("Palindrome words:", [w for w in words if len(w) > 1 and w.lower() == w[::-1].lower()])
print("Reversed words:", [w[::-1] for w in words])

masked = text[:3] + "*" * max(0, len(text) - 6) + text[-3:] if len(text) > 6 else "*" * len(text)
print("Masked preview:", masked)

rules = [
    len(password) >= 10,
    any(c.isupper() for c in password) and any(c.islower() for c in password),
    any(c.isdigit() for c in password),
    any(not c.isalnum() and not c.isspace() for c in password),
    " " not in password
]
print("\nPassword strength:", sum(rules), "/ 5")
for i, passed in enumerate(rules, 1):
    print("Rule", i, ":", "Passed" if passed else "Failed")
