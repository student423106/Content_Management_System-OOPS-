class Auth:
    def __init__(self, users_file):
        self.users_file = users_file

    def login(self):
        username = input("Username: ")
        password = input("Password: ")

        try:
            with open(self.users_file, "r") as f:
                for line in f:
                    u, p = line.strip().split("|")
                    if u == username and p == password:
                        print("Login successful!")
                        return username
        except FileNotFoundError:
            print("Users file not found.")

        print("Login failed!")
        return None

    def signup(self):
        username = input("Choose username: ")
        password = input("Choose password: ")

        with open(self.users_file, "a") as f:
            f.write(f"{username}|{password}\n")

        print("Signup successful!")
