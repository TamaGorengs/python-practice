# 🎯 Challenge 04: Vulnerability Log Parser

## 📋 Mission Briefing
As a pentester, you generate lots of scan logs. Build a tool that reads a vulnerability log file, parses it, and generates a summary report.

## ✅ Requirements

Write a program called `vuln_parser.py` that:

1. **Reads a log file** called `scan_results.txt`
2. **Parses each line** to extract:
   - Severity level (CRITICAL, HIGH, MEDIUM, LOW)
   - Vulnerability name
   - Affected host
3. **Generates a summary** showing:
   - Total vulnerabilities found
   - Count by severity level
   - List of affected hosts
4. **Saves the summary** to a new file called `summary_report.txt`

## 📝 Sample Input File (`scan_results.txt`)

Create this file first with the following content:
```
CRITICAL: SQL Injection found on 192.168.1.100
HIGH: Cross-Site Scripting (XSS) found on 192.168.1.101
MEDIUM: Information Disclosure found on 192.168.1.100
LOW: Missing Security Headers found on 192.168.1.102
CRITICAL: Remote Code Execution found on 192.168.1.103
HIGH: Authentication Bypass found on 192.168.1.101
MEDIUM: Weak Encryption found on 192.168.1.100
CRITICAL: Command Injection found on 192.168.1.100
LOW: Directory Listing found on 192.168.1.104
HIGH: Insecure Deserialization found on 192.168.1.103
```

## 📝 Expected Output

**Console output:**
```
=== Vulnerability Summary ===

Total vulnerabilities: 10

By Severity:
  CRITICAL: 3
  HIGH: 3
  MEDIUM: 2
  LOW: 2

Affected Hosts:
  - 192.168.1.100
  - 192.168.1.101
  - 192.168.1.102
  - 192.168.1.103
  - 192.168.1.104

Summary saved to summary_report.txt
```

**File `summary_report.txt`:**
```
VULNERABILITY SCAN SUMMARY REPORT
==================================

Total Vulnerabilities Found: 10

Breakdown by Severity:
- CRITICAL: 3
- HIGH: 3
- MEDIUM: 2
- LOW: 2

Affected Hosts (5 unique):
- 192.168.1.100
- 192.168.1.101
- 192.168.1.102
- 192.168.1.103
- 192.168.1.104
```

## 🎓 New Skills You'll Learn
- **Reading files** - `open()`, `read()`, `readlines()`
- **Writing files** - creating and writing to new files
- **String parsing** - `.split()`, `.strip()`, extracting data
- **File handling** - `with` statement, proper file closing
- **Data aggregation** - counting occurrences, collecting unique items

## 💡 Hints (Don't Read Until You're Stuck!)

<details>
<summary>Hint 1: Reading the File</summary>

Use the `with` statement to safely open and read files:
```python
with open("scan_results.txt", "r") as file:
    lines = file.readlines()  # Returns a list of lines

# Now you can loop through lines
for line in lines:
    print(line.strip())  # .strip() removes newline characters
```
</details>

<details>
<summary>Hint 2: Parsing Each Line</summary>

Each line has the format: `SEVERITY: Description found on IP`

You can split by `:` and `found on`:
```python
line = "CRITICAL: SQL Injection found on 192.168.1.100"

# Split by colon to get severity
parts = line.split(":")
severity = parts[0].strip()  # "CRITICAL"

# Split by "found on" to get IP
ip_parts = line.split("found on")
ip = ip_parts[1].strip()  # "192.168.1.100"
```
</details>

<details>
<summary>Hint 3: Counting by Severity</summary>

Use a dictionary to count occurrences:
```python
severity_count = {
    "CRITICAL": 0,
    "HIGH": 0,
    "MEDIUM": 0,
    "LOW": 0
}

# When you parse a line and find the severity:
severity_count[severity] += 1  # Increment the count
```
</details>

<details>
<summary>Hint 4: Collecting Unique Hosts</summary>

Use a **set** to automatically handle uniqueness:
```python
affected_hosts = set()  # Sets only store unique values

# When you parse a line and extract the IP:
affected_hosts.add(ip)

# Convert to list when you need to display:
host_list = list(affected_hosts)
```

**New concept:** Sets are like lists but only store unique values!
</details>

<details>
<summary>Hint 5: Writing to a File</summary>

```python
with open("summary_report.txt", "w") as file:
    file.write("VULNERABILITY SCAN SUMMARY REPORT\n")
    file.write("==================================\n\n")
    file.write(f"Total Vulnerabilities Found: {total}\n\n")
    # ... write more lines ...
```

Use `"w"` mode to write (creates new file or overwrites existing).
</details>

<details>
<summary>Hint 6: Overall Structure</summary>

```python
# 1. Initialize counters and storage
severity_count = {"CRITICAL": 0, "HIGH": 0, "MEDIUM": 0, "LOW": 0}
affected_hosts = set()
total = 0

# 2. Read and parse the file
with open("scan_results.txt", "r") as file:
    for line in file:
        # Parse the line
        # Extract severity and IP
        # Update counters
        total += 1
        severity_count[severity] += 1
        affected_hosts.add(ip)

# 3. Display summary to console
print("=== Vulnerability Summary ===")
# ... print stats ...

# 4. Write summary to file
with open("summary_report.txt", "w") as file:
    # ... write report ...

print("Summary saved to summary_report.txt")
```
</details>

---

## 🚀 When You're Done

1. Create `scan_results.txt` with the sample data above
2. Write `vuln_parser.py` to parse it
3. Run your program
4. Check that `summary_report.txt` was created correctly
5. Show me your code!

**Pro Tip:** Test your parsing logic on ONE line first before processing the whole file. Make sure you can extract severity and IP correctly from a single line.

**Important:** Always use the `with` statement when working with files - it automatically closes them even if errors occur!

Good luck! This introduces file I/O which is super useful for pentesting automation! 💪
