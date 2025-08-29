from auth import Auth
from content import ContentManager
from media import MediaManager

class CMS:
    def __init__(self):
        self.auth = Auth("data/users.txt")
        self.content_manager = ContentManager("data/contents.txt")
        self.media_manager = MediaManager("data/media.txt")
        self.current_user = None

    def main_menu(self):
        while True:
            print("\n===== CMS MENU =====")
            print("1. Manage Content")
            print("2. Manage Media")
            print("3. Logout")
            choice = input("Enter choice: ")

            if choice == "1":
                self.content_manager.menu()
            elif choice == "2":
                self.media_manager.menu()
            elif choice == "3":
                break
            else:
                print("Invalid choice.")

    def run(self):
        while True:
            print("\n===== WELCOME TO PY-CMS =====")
            print("1. Login")
            print("2. Signup")
            print("3. Exit")
            choice = input("Enter choice: ")

            if choice == "1":
                user = self.auth.login()
                if user:
                    self.current_user = user
                    self.main_menu()
            elif choice == "2":
                self.auth.signup()
            elif choice == "3":
                print("Exiting CMS...")
                break
            else:
                print("Invalid choice.")

if __name__ == "__main__":
    cms = CMS()
    cms.run()
