import re

common_passwords = ["password", "123456", "qwerty", "admin"]

def analyze_password(password):
    score = 0
    feedback = []

    # Length check
    if len(password) >= 12:
        score += 30
    elif len(password) >= 8:
        score += 20
    else:
        feedback.append("Use at least 8 characters")

    # Complexity checks
    if re.search(r"[A-Z]", password):
        score += 15
    else:
        feedback.append("Add uppercase letters")

    if re.search(r"[a-z]", password):
        score += 15
    else:
        feedback.append("Add lowercase letters")

    if re.search(r"\d", password):
        score += 15
    else:
        feedback.append("Add numbers")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 15
    else:
        feedback.append("Add special characters")

    # Common password check
    if password.lower() not in common_passwords:
        score += 10
    else:
        feedback.append("Avoid common passwords")

    # Strength level
    if score >= 80:
        strength = "Strong"
    elif score >= 50:
        strength = "Moderate"
    else:
        strength = "Weak"

    return {
        "score": score,
        "strength": strength,
        "feedback": feedback
    }

# Run the program
password = input("Enter password: ")

result = analyze_password(password)

print("\nPassword Strength:", result["strength"])
print("Score:", result["score"])

if result["feedback"]:
    print("\nSuggestions:")
    for item in result["feedback"]:
        print("-", item)