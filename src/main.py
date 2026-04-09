from models.contact import Contact
from models.addressbook import AddressBook
from ui.ui import main_menu
from utilities.helper import get_input
from ui.contact_operations import add_contact, edit_contact

address_book = AddressBook()


def main():
    while True:
        main_menu()
        option = input("Enter your choice: ")
        if option == "1":
            add_contact(address_book)
        elif option == "2":
            address_book.display_contacts()
            input("Press Enter to continue...")
        elif option == "3":
            edit_contact(address_book)
        elif option == "4":
            break


if __name__ == "__main__":
    main()