# 🎯 Challenge 03: Port Scanner Tracker

## 📋 Mission Briefing
As a pentester, you scan multiple hosts and discover open ports. Build a tool that tracks which ports are open on different IP addresses.

## ✅ Requirements

Write a program called `port_scanner_tracker.py` that:

1. **Shows a menu** with these options:
   ```
   === Port Scanner Tracker ===
   1. Add open port for a host
   2. View all hosts and their open ports
   3. Search ports for a specific host
   4. Count total hosts scanned
   5. Exit
   ```

2. **Option 1 - Add open port:**
   - Ask for IP address (e.g., `192.168.1.100`)
   - Ask for port number (e.g., `80`)
   - Store this information
   - If it's a new host, create an entry for it
   - If the host already exists, add the port to its list
   - Print confirmation

3. **Option 2 - View all hosts:**
   - Display each host and its open ports
   - Format: `192.168.1.100: [80, 443, 22]`
   - If no hosts scanned yet, print "No hosts scanned yet"

4. **Option 3 - Search for specific host:**
   - Ask for IP address
   - If found, display its open ports
   - If not found, print "Host not found"

5. **Option 4 - Count total hosts:**
   - Print the number of unique hosts scanned

6. **Option 5 - Exit:**
   - Print "Goodbye!" and exit

## 📝 Example Output

```
=== Port Scanner Tracker ===
1. Add open port for a host
2. View all hosts and their open ports
3. Search ports for a specific host
4. Count total hosts scanned
5. Exit

Choose option: 1
Enter IP address: 192.168.1.100
Enter port number: 80
✓ Added port 80 to 192.168.1.100

Choose option: 1
Enter IP address: 192.168.1.100
Enter port number: 443
✓ Added port 443 to 192.168.1.100

Choose option: 2
Scanned hosts:
192.168.1.100: [80, 443]

Choose option: 3
Enter IP address: 192.168.1.100
Open ports on 192.168.1.100: [80, 443]

Choose option: 4
Total hosts scanned: 1

Choose option: 5
Goodbye!
```

## 🎓 New Skills You'll Learn
- **Dictionaries** - storing key-value pairs (IP → list of ports)
- **Nested data structures** - dictionary with lists as values
- **Dictionary methods** - `.keys()`, `.get()`, checking if key exists
- **Functions** (optional but recommended) - organizing your code

## 💡 Hints (Don't Read Until You're Stuck!)

<details>
<summary>Hint 1: Data Structure</summary>

Use a **dictionary** where:
- **Key** = IP address (string)
- **Value** = List of ports (list of integers)

Example:
```python
scan_results = {
    "192.168.1.100": [80, 443, 22],
    "192.168.1.101": [3389, 445]
}
```
</details>

<details>
<summary>Hint 2: Adding Ports</summary>

When adding a port:
1. Check if the IP already exists in the dictionary
2. If YES: append the port to its existing list
3. If NO: create a new entry with a list containing just that port

```python
ip = input("Enter IP address: ")
port = int(input("Enter port number: "))  # Convert to integer!

if ip in scan_results:
    scan_results[ip].append(port)  # Add to existing list
else:
    scan_results[ip] = [port]  # Create new list with one port
```
</details>

<details>
<summary>Hint 3: Viewing All Hosts</summary>

Loop through the dictionary:
```python
for ip, ports in scan_results.items():
    print(f"{ip}: {ports}")
```

The `.items()` method gives you both key and value!
</details>

<details>
<summary>Hint 4: Searching for a Host</summary>

```python
search_ip = input("Enter IP address: ")

if search_ip in scan_results:
    print(f"Open ports on {search_ip}: {scan_results[search_ip]}")
else:
    print("Host not found")
```
</details>

<details>
<summary>Hint 5: Counting Hosts</summary>

```python
print(f"Total hosts scanned: {len(scan_results)}")
```

`len()` on a dictionary returns the number of keys!
</details>

<details>
<summary>Bonus Hint: Using Functions (Optional)</summary>

You can organize your code with functions:
```python
def add_port(scan_results):
    ip = input("Enter IP address: ")
    port = int(input("Enter port number: "))
    
    if ip in scan_results:
        scan_results[ip].append(port)
    else:
        scan_results[ip] = [port]
    
    print(f"✓ Added port {port} to {ip}")

# Then in your main loop:
if choice == "1":
    add_port(scan_results)
```

This makes your code cleaner and easier to read!
</details>

---

## 🚀 When You're Done

1. Save your solution as `port_scanner_tracker.py`
2. Test all menu options
3. Try adding multiple ports to the same host
4. Try adding ports to different hosts
5. Show me your code when ready!

**Pro Tip:** Start with the basic structure (menu + while loop) like you did in Challenge 02. Then add the dictionary operations one option at a time.

**Important:** When getting port input, convert it to an integer: `port = int(input("Enter port: "))`

Good luck! This one is a bit more challenging, but you've got the skills! 💪
