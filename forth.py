def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args



def add_contact(args, contacts):
    try:
        name, phone = args
        contacts[name] = phone
        return "Contact added."
    except ValueError:
        return "Uncorrect data"


def change_contact(args, contacts):
    try:
        name, phone = args
        if contacts.get(name) == None:
            return "Contact doesn't exist."
        contacts[name] = phone
        return "Contact updated."
    except ValueError:
        return "Uncorrect data"


def phone_contact(args, contacts):
    try:
        name = args[0]
        if contacts.get(name) == None:
            return "Contact doesn't exist."
        return contacts.get(name)
    except ValueError:
        return "Uncorrect data"


def all_contact(contacts):
    return "\n".join([f"{name}: {phone}" for name, phone in contacts.items()])


def main():
    contacts = {}
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(phone_contact(args, contacts))
        elif command == "all":
            print(all_contact(contacts))
        else:
            print("Invalid command.")

if __name__ == "__main__":
    main()
