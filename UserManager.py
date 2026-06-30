import time
import os
import sys

def clean_screen():
    os.system("cls" if os.name == "nt" else "clear")

def loading_animation(message="Loading", dots=3, delay=0.5):
    print(message, end="")
    for _ in range(dots):
        time.sleep(delay)
        print(".", end="")
        sys.stdout.flush()
    print()

class Gym:
    def __init__(self, membershipID, first_name, last_name, email, status, notes):
        self.membershipID = membershipID
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.status = status
        self.notes = notes

    def display(self):
        print(f"Membership ID:    {self.membershipID}")
        print(f"First Name:       {self.first_name}")
        print(f"Last Name:        {self.last_name}")
        print(f"Email:            {self.email}")
        print(f"Membership Status:{self.status}")
        print(f"Member Notes:     {self.notes}")
        print("_" * 20)

def create_member():
    membershipID = input("Enter Membership ID: ")
    first_name = input("Enter Member's First Name: ").lower()
    last_name  = input("Enter Member's Last Name: ").lower()
    email = input("Enter Member's Email: ")
    status = input("Enter Member's Status (active/inactive) or press Enter: ").lower()
    if status == "":
        status = "inactive"
    notes = input("Add a note: ")
    return Gym(membershipID, first_name, last_name, email, status, notes)

new_members = []
while True:
    clean_screen()
    print("\n<<< Welcome to Gym Membership Management >>>\n\n")
    print("Please choose an action from down below: \n")
    print("1. Add a new Member.")
    print("2. Display all Members.")
    print("3. Search for a Member.")
    print("4. Exit.")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        clean_screen()
        loading_animation("Processing")
        new_members.append(create_member())
        print("\n(( Member Added Successfully ✅ ))")
        time.sleep(2)
    elif choice == "2":
        if new_members:
            clean_screen()
            loading_animation("Displaying")
            print("_" * 20)
            for i in new_members:
                i.display()
                time.sleep(1)
        else:
            clean_screen()
            print(" Empty List ❔, Please add Members to display.")
            time.sleep(1)
        input("Press Enter to return to the Main Page >> ")
        clean_screen()
    elif choice == "3":
        clean_screen()
        print("Search by:\n")
        print("1. Membership ID.")
        print("2. First Name.")
        print("3. Member's Email.")
        print("4. Membership Status.")
        print("5. Exit.")

        option = input("\nEnter your choice: ")
        if new_members:
            clean_screen()
            if option == "1":
                id = input("Enter the Membership ID: ")
                matches = [m for m in new_members if m.membershipID == id]
            elif option == "2":
                name = input("Enter the Member's First Name: ").lower()
                matches = [m for m in new_members if m.first_name == name]
            elif option == "3":
                email = input("Enter Member's Email: ")
                matches = [m for m in new_members if m.email == email]
            elif option == "4":
                status = input("Enter Member's Status (active/inactive): ").lower()
                matches = [m for m in new_members if m.status == status]
            elif option == "5":
                loading_animation("Returning")
                continue
            else:
                print("Invalid Input ❌, try again.")
                time.sleep(1)
                input("Press Enter to return to the Main Page >> ")
                clean_screen()
                continue

            loading_animation("Searching")
            if matches:
                for m in matches:
                    print("_" * 20)
                    m.display()
                    time.sleep(0.5)
            else:
                print("❌ No member found with that input.")

            input("Press Enter to return to the Main Page >> ")
            clean_screen()
        else:
            clean_screen()
            print("Empty List ❔, Please add Members to search for.")
            time.sleep(1)
            input("Press Enter to return to the Main Page >> ")
            clean_screen()
    elif choice == "4":
        clean_screen()
        loading_animation("Exiting")
        break
    else:
        clean_screen()
        print("❌ Invalid Input ❌, try again.")
        time.sleep(1)
        input("Press Enter to return to the Main Page >> ")
        clean_screen()
