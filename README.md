# 🔐 Password Strength Checker (Python)

A simple Python tool that checks the **strength of a password** based on length, numbers, uppercase/lowercase letters, and special characters.

---

## 🚀 Features

- Checks password length
- Detects lowercase letters
- Detects uppercase letters
- Detects digits (0–9)
- Detects special symbols (! @ # $ % etc.)
- Gives suggestions to improve password strength
- Rates password as:
  - Very Weak
  - Weak
  - Medium
  - Strong
  - Very Strong

---

## 🧠 How It Evaluates Strength

| Condition | Score |
|----------|------|
| Length ≥ 8 | +1 |
| Length ≥ 12 | +1 |
| Has lowercase | +1 |
| Has uppercase | +1 |
| Has number | +1 |
| Has special symbol | +1 |

Total Score decides final strength.

---

## ▶ How to Run

### 1️⃣ Install Python  
Download from https://www.python.org

### 2️⃣ Run the script:

```bash
python password_checker.py
