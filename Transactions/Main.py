import Menu.menu as menu
import persistence.users_store as us
import persistence.records_store as rs



def main():
    us.load_users()
    rs.load_records()
    menu.main_menu()


if __name__ == "__main__":
    main()

    