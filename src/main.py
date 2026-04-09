from models.contact import Contact
from models.addressbook import AddressBook
from ui.ui import main_menu
from utilities.helper import get_input

address_book = AddressBook()


def add_contact():
    try:
        fields = [
            "First Name",
            "Last Name",
            "Phone Number",
            "Email",
            "Address",
            "City",
            "State",
            "Zip Code",
        ]

        values = [get_input(field) for field in fields]

        address_book.add_contact(Contact(*values))

    except Exception as e:
        print(f"Error adding contact: {e}")


def main():
    while True:
        main_menu()
        option = input("Enter your choice: ")
        if option == "1":
            add_contact()
        elif option == "2":
            address_book.display_contacts()
            input("Press Enter to continue...")
        elif option == "3":
            break


if __name__ == "__main__":
    main()