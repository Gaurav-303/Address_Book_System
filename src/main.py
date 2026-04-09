from models.addressbook import AddressBook
from models.contact import Contact
from ui.ui import main_menu
from ui.contact_operations import add_contact, edit_contact, delete_contact

address_book = AddressBook()

address_book.add_contact(
    Contact(
        "John",
        "Doe",
        "1234567890",
        "john.doe@example.com",
        "123 Main St",
        "Anytown",
        "CA",
        "12345",
    )
)


def main():
    while True:
        main_menu()
        option = input("Enter your choice: ")
        if option == "1":
            add_contact(address_book)
            input("Press Enter to continue...")
        elif option == "2":
            address_book.display_contacts()
            input("Press Enter to continue...")
        elif option == "3":
            edit_contact(address_book)
            input("Press Enter to continue...")
        elif option == "4":
            delete_contact(address_book)
            input("Press Enter to continue...")
        elif option == "5":
            break


if __name__ == "__main__":
    main()