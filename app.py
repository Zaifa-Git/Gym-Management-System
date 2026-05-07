from .manager import GymManager

VALID_MEMBERSHIP_TYPES = ["Basic", "Standard", "Premium"]


def print_menu() -> None:
    print("\nGym Management System")
    print("1. Add a member")
    print("2. List members")
    print("3. Update a member")
    print("4. Remove a member")
    print("5. View membership summary")
    print("6. Exit")


def get_membership_type() -> str:
    print("Choose membership type:")
    for index, membership in enumerate(VALID_MEMBERSHIP_TYPES, start=1):
        print(f"{index}. {membership}")

    while True:
        choice = input("Select type number: ")
        if not choice.isdigit():
            print("Please enter a valid number.")
            continue

        index = int(choice)
        if 1 <= index <= len(VALID_MEMBERSHIP_TYPES):
            return VALID_MEMBERSHIP_TYPES[index - 1]

        print("Selection out of range. Try again.")


def run_app() -> None:
    manager = GymManager()

    while True:
        print_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Member name: ").strip()
            age = input("Member age: ")
            if not age.isdigit():
                print("Age must be a number.")
                continue
            membership_type = get_membership_type()
            member = manager.add_member(name=name, age=int(age), membership_type=membership_type)
            print(f"Member added: {member.member_id} - {member.name}")

        elif choice == "2":
            members = manager.list_members()
            if not members:
                print("No members found.")
                continue
            for member in members:
                print(f"{member.member_id}: {member.name}, age {member.age}, type {member.membership_type}, joined {member.join_date}")

        elif choice == "3":
            member_id = input("Member ID to update: ")
            if not member_id.isdigit():
                print("Member ID must be a number.")
                continue
            member = manager.find_member(int(member_id))
            if not member:
                print("Member not found.")
                continue
            name = input(f"New name ({member.name}): ").strip() or member.name
            age_input = input(f"New age ({member.age}): ").strip()
            age = int(age_input) if age_input.isdigit() else member.age
            membership_type = get_membership_type()
            manager.update_member(member_id=int(member_id), name=name, age=age, membership_type=membership_type)
            print("Member updated.")

        elif choice == "4":
            member_id = input("Member ID to remove: ")
            if not member_id.isdigit():
                print("Member ID must be a number.")
                continue
            if manager.remove_member(int(member_id)):
                print("Member removed.")
            else:
                print("Member not found.")

        elif choice == "5":
            summary = manager.membership_summary()
            if not summary:
                print("No members registered yet.")
                continue
            print("Membership summary:")
            for membership_type, count in summary.items():
                print(f"{membership_type}: {count}")

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Please enter a valid option.")
