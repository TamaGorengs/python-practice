# 🎯 Challenge 01: Password Strength Checker

## 📋 Mission Briefing
As a pentester, you often encounter weak passwords. Build a tool that checks if a password meets basic security requirements.

## ✅ Requirements

Write a program called `password_checker.py` that:

1. **Asks the user to enter a password**
2. **Checks if the password meets these criteria:**
   - At least 8 characters long
   - Contains at least one uppercase letter (A-Z)
   - Contains at least one lowercase letter (a-z)
   - Contains at least one number (0-9)
   - Contains at least one special character (!@#$%^&*)

3. **Provides feedback:**
   - If ALL criteria are met: Print "✓ Strong password!"
   - If ANY criteria fail: Print specifically WHICH requirements are missing

## 📝 Example Output

```
Enter a password to check: hello

✗ Password too weak!
Missing requirements:
- Must be at least 8 characters long
- Must contain at least one uppercase letter
- Must contain at least one number
- Must contain at least one special character
```

```
Enter a password to check: SecureP@ss123

✓ Strong password!
```

## 🎓 Skills This Tests
- Input handling
- String methods
- Conditional logic (if/elif/else)
- Checking multiple conditions
- Loops (optional, there are multiple ways to solve this)

## 📌 Rules
1. **No looking up the full solution** - struggle for at least 20-30 minutes
2. **You CAN Google** individual things like "how to check if string has uppercase python"
3. **Break it down** - start by just checking length, then add more checks
4. **Test as you go** - don't write everything at once

## 💡 Hints (Don't Read Until You're Stuck!)

<details>
<summary>Hint 1: Getting Started</summary>

Start simple:
1. First, just get the user input and print it back
2. Then add ONE check (like length)
3. Then add another check
4. Build it piece by piece
</details>

<details>
<summary>Hint 2: Checking for Character Types</summary>

Python strings have useful methods:
- `.isupper()` checks if a character is uppercase
- `.islower()` checks if a character is lowercase  
- `.isdigit()` checks if a character is a number
- You'll need to loop through each character to check
</details>

<details>
<summary>Hint 3: Structure</summary>

One approach:
```python
password = input("Enter a password: ")

# Check each requirement
has_length = len(password) >= 8
has_upper = False
has_lower = False
# ... etc

# Loop through each character
for char in password:
    # Check what type each character is
    
# Print results based on what you found
```
</details>

---

## 🚀 When You're Done

1. Save your solution as `password_checker.py`
2. Test it with different passwords
3. Let me know when you're ready - I'll review your approach and we'll discuss it together!

Take your time. The struggle is where the learning happens! 💪
