subdomain_list = []

while True:
    print("=== Subdomain Collector ===")
    print("1. Add subdomain")
    print("2. View all subdomains")
    print("3. Check if subdomain exists")
    print("4. Count total subdomains")
    print("5. Exit")

    user_input = input("Please select: ")

    if user_input == "1":
        new_subdomain = input("Please Enter the subdomain: ")
        if new_subdomain in subdomain_list:
            print("Already added")
        else:
            subdomain_list.append(new_subdomain)
            print("Added")
    elif user_input == "2":
        if len(subdomain_list) == 0:
            print("No subdomain to be listed")
        else:
            print("Collected Subdomains:")
            for sub in subdomain_list:
                print(f"- {sub}")
    elif user_input == "3":
        check_subdomain = input("Please Enter the subdomain: ")
        if check_subdomain in subdomain_list:
            print("Found")
        else:
            print("Not Found")
    elif user_input == "4":
        print(len(subdomain_list))
    elif user_input == "5":
        print("Goodbye!")
        break
    else:
        print("Please select the options")