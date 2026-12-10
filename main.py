
import random

# Independent Work 1
# Discretionary Access Control (DAC)
# Variant 21: 7 subjects, 3 objects
# Student: Arailym Tolendi

READ = 4
WRITE = 2
DELEGATE = 1
FULL_ACCESS = 7

users = [
    "Administrator",
    "Arailym",
    "User1",
    "User2",
    "User3",
    "User4",
    "Guest"
]

objects = ["Object1", "Object2", "Object3"]

permissions = {
    0: "Deny",
    1: "Delegate Rights",
    2: "Write",
    3: "Write, Delegate Rights",
    4: "Read",
    5: "Read, Delegate Rights",
    6: "Read, Write",
    7: "Full Access"
}


# Generate the access matrix
def generate_matrix():
    matrix = {}

    for user in users:
        if user == "Administrator":
            matrix[user] = [FULL_ACCESS] * len(objects)
        else:
            matrix[user] = [
                random.randint(0, 7) for obj in objects
            ]

    return matrix


access_matrix = generate_matrix()


# Display the access matrix
def show_matrix():
    print("\n========== ACCESS MATRIX ==========")
    print(f"{'Subject':<16}", end="")

    for obj in objects:
        print(f"{obj:<30}", end="")

    print()

    for user in users:
        print(f"{user:<16}", end="")

        for value in access_matrix[user]:
            print(f"{permissions[value]:<30}", end="")

        print()

    print("=" * 106)


# Display user's permissions
def show_permissions(user):
    print("\nYour permissions:")

    for i, obj in enumerate(objects):
        value = access_matrix[user][i]
        print(f"{obj}: {permissions[value]}")


# Select an object
def select_object():
    try:
        number = int(input("Enter object number (1-3): "))

        if 1 <= number <= len(objects):
            return number - 1

    except ValueError:
        pass

    print("Invalid object number.")
    return None


# Check read or write permission
def execute_operation(user, command):
    index = select_object()

    if index is None:
        return

    required = READ if command == "read" else WRITE

    if access_matrix[user][index] & required:
        print("Operation succeeded.")
    else:
        print("Operation denied. You do not have permission.")


# Delegate access rights
def grant_permission(user):
    index = select_object()

    if index is None:
        return

    current = access_matrix[user][index]

    if not current & DELEGATE:
        print("Operation denied. No delegation permission.")
        return

    rights = {
        "read": READ,
        "write": WRITE,
        "delegate": DELEGATE
    }

    right = input(
        "Which right (read/write/delegate): "
    ).strip().lower()

    if right not in rights:
        print("Invalid permission.")
        return

    target = input("Grant permission to user: ").strip()

    if target not in users:
        print("User does not exist.")
        return

    required = rights[right]

    if not current & required:
        print("Operation denied. You cannot grant a right you do not possess.")
        return

    access_matrix[target][index] |= required

    print("Operation succeeded.")
    print("Access matrix updated successfully.")


# Interactive user session
def user_session(user):
    print(f"\nIdentification succeeded. Welcome, {user}!")
    show_permissions(user)

    print("\nAvailable commands:")
    print("read, write, grant, permissions, matrix, quit")

    while True:
        command = input(
            "\nAwaiting your commands> "
        ).strip().lower()

        if command in ["read", "write"]:
            execute_operation(user, command)

        elif command == "grant":
            grant_permission(user)

        elif command == "permissions":
            show_permissions(user)

        elif command == "matrix":
            if user == "Administrator":
                show_matrix()
            else:
                print("Operation denied. Administrator only.")

        elif command == "quit":
            print(f"Session for {user} ended. Goodbye!")
            break

        else:
            print("Unknown command. Try again.")


# Main program
def main():
    print("DISCRETIONARY ACCESS CONTROL SYSTEM")
    print("Independent Work 1 - Variant 21")
    print("Student: Arailym Tolendi")
    print("Subjects: 7 | Objects: 3")

    show_matrix()

    print("\nAvailable users:")
    print(", ".join(users))

    while True:
        user = input("\nUser (or exit): ").strip()

        if user.lower() == "exit":
            print("Program terminated.")
            break

        if user not in users:
            print("Identification failed. Unknown user.")
            continue

        user_session(user)


if __name__ == "__main__":
    main()
