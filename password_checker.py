import string

def check_password_strength(password: str) -> str:
    length = len(password)

    has_lower = any(c.islower() for c in password)
    has_upper = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(c in string.punctuation for c in password)

    score = 0

    # 1. Length check
    if length >= 8:
        score += 1
    if length >= 12:
        score += 1

    # 2. Character type checks
    if has_lower:
        score += 1
    if has_upper:
        score += 1
    if has_digit:
        score += 1
    if has_symbol:
        score += 1

    # Decide strength based on score
    if score <= 2:
        return "Very Weak"
    elif score == 3:
        return "Weak"
    elif score == 4:
        return "Medium"
    elif score == 5:
        return "Strong"
    else:
        return "Very Strong"


def main():
    print("=== Password Strength Checker ===")
    password = input("Enter a password to check: ")

    strength = check_password_strength(password)
    print(f"Password strength: {strength}")

    # Give some suggestions
    print("\nSuggestions:")
    if len(password) < 8:
        print("- Use at least 8 characters.")
    if not any(c.islower() for c in password):
        print("- Add some lowercase letters (a-z).")
    if not any(c.isupper() for c in password):
        print("- Add some uppercase letters (A-Z).")
    if not any(c.isdigit() for c in password):
        print("- Add some numbers (0-9).")
    if not any(c in string.punctuation for c in password):
        print("- Add some special characters (!, @, #, $, etc.)")
    if len(password) >= 12 and all([
        any(c.islower() for c in password),
        any(c.isupper() for c in password),
        any(c.isdigit() for c in password),
        any(c in string.punctuation for c in password)
    ]):
        print("- This is already a strong password 👍")


if __name__ == "__main__":
    main()
