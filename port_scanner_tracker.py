tracker_list = {}

while True:

    print("\n=== Port Scanner Tracker ===")
    print("1. Add open port for a host")
    print("2. View all hosts and their open ports")
    print("3. Search ports for a specific host")
    print("4. Count total hosts scanned")
    print("5. Exit\n")

    user_choice = input("Please select options: ")

    if user_choice == "1":
        new_ip = input("Please enter the IP address: ")
        new_port = int(input("Please enter the Port: "))
        if new_ip in tracker_list:
            tracker_list[new_ip].append(new_port)
        else:
            tracker_list[new_ip] = [new_port]
        print(f"✓ Added port {new_port} to {new_ip}")

    elif user_choice == "2":
        # TODO: Add check for empty list and print "No hosts scanned yet"
        # TODO: Add header "Scanned hosts:" before the list
        for key, value in tracker_list.items():
            print(f"IP {key} : Port {value}")

    elif user_choice == "3":
        ip_search = input("Please enter the IP address: ")
        if ip_search in tracker_list:
            # TODO: Make output more descriptive: f"Open ports on {ip_search}: {tracker_list[ip_search]}"
            print(tracker_list[ip_search])
        # TODO: Add else clause to print "✗ Host not found" when IP doesn't exist

    elif user_choice == "4":
        # TODO: Make output more descriptive: f"Total hosts scanned: {len(tracker_list)}"
        print(len(tracker_list))

    elif user_choice == "5":
        print("Goodbye!")
        break

    else:
        print("Please select one of the above!")