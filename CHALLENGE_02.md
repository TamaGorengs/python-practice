# 🎯 Challenge 02: Subdomain Collector

## 📋 Mission Briefing
As a pentester, you often discover multiple subdomains during reconnaissance. Build a tool that collects subdomains and checks for duplicates (common in recon output).

## ✅ Requirements

Write a program called `subdomain_collector.py` that:

1. **Shows a menu** with these options:
   ```
   === Subdomain Collector ===
   1. Add subdomain
   2. View all subdomains
   3. Check if subdomain exists
   4. Count total subdomains
   5. Exit
   ```

2. **Option 1 - Add subdomain:**
   - Ask user to enter a subdomain (e.g., `mail.example.com`)
   - If it's already in the list, print "Already exists!"
   - If it's new, add it and print "Added!"

3. **Option 2 - View all subdomains:**
   - Print all collected subdomains, one per line
   - If list is empty, print "No subdomains collected yet"

4. **Option 3 - Check if subdomain exists:**
   - Ask user to enter a subdomain to search for
   - Print "Found!" or "Not found"

5. **Option 4 - Count total:**
   - Print the total number of unique subdomains collected

6. **Option 5 - Exit:**
   - Print "Goodbye!" and stop the program

7. **Keep looping** until user chooses option 5

## 📝 Example Output

```
=== Subdomain Collector ===
1. Add subdomain
2. View all subdomains
3. Check if subdomain exists
4. Count total subdomains
5. Exit

Choose option: 1
Enter subdomain: mail.example.com
✓ Added!

Choose option: 1
Enter subdomain: mail.example.com
✗ Already exists!

Choose option: 2
Collected subdomains:
- mail.example.com

Choose option: 4
Total: 1 subdomain(s)

Choose option: 5
Goodbye!
```

## 🎓 New Skills You'll Learn
- **Lists** - storing multiple items
- **While loops** - keeping program running
- **List methods** - `.append()`, `in` operator
- **User menus** - building interactive CLI tools

## 💡 Hints (Don't Read Until You're Stuck!)

<details>
<summary>Hint 1: Getting Started</summary>

You'll need:
1. An empty list to store subdomains: `subdomains = []`
2. A `while True:` loop to keep the program running
3. An `if/elif/else` chain to handle menu choices
4. A `break` statement to exit the loop when user chooses option 5
</details>

<details>
<summary>Hint 2: List Operations</summary>

Useful list operations:
- Add item: `my_list.append(item)`
- Check if item exists: `if item in my_list:`
- Count items: `len(my_list)`
- Loop through items: `for item in my_list:`
</details>

<details>
<summary>Hint 3: Menu Structure</summary>

```python
subdomains = []

while True:
    print("\n=== Subdomain Collector ===")
    print("1. Add subdomain")
    # ... print other options ...
    
    choice = input("\nChoose option: ")
    
    if choice == "1":
        # Handle adding subdomain
    elif choice == "2":
        # Handle viewing all
    # ... handle other choices ...
    elif choice == "5":
        print("Goodbye!")
        break  # Exit the while loop
    else:
        print("Invalid option!")
```
</details>

<details>
<summary>Hint 4: Checking for Duplicates</summary>

Before adding a subdomain:
```python
subdomain = input("Enter subdomain: ")

if subdomain in subdomains:
    print("✗ Already exists!")
else:
    subdomains.append(subdomain)
    print("✓ Added!")
```
</details>

---

## 🚀 When You're Done

1. Save your solution as `subdomain_collector.py`
2. Test all 5 menu options
3. Try adding duplicates to make sure it catches them
4. Show me your code when ready!

**Pro Tip:** Start by just getting the menu to display and loop. Then add functionality one option at a time. Don't try to build everything at once!

Good luck! 💪
