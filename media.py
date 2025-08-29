class MediaManager:
    def __init__(self, media_file):
        self.media_file = media_file

    def menu(self):
        while True:
            print("\n===== MEDIA MENU =====")
            print("1. Add Media Reference")
            print("2. List Media")
            print("3. Back")
            choice = input("Enter choice: ")

            if choice == "1":
                self.add_media()
            elif choice == "2":
                self.list_media()
            elif choice == "3":
                break
            else:
                print("Invalid choice.")

    def add_media(self):
        filename = input("Enter filename: ")

        try:
            with open(self.media_file, "r") as f:
                lines = f.readlines()
            next_id = len(lines) + 1
        except FileNotFoundError:
            next_id = 1

        with open(self.media_file, "a") as f:
            f.write(f"{next_id}|{filename}\n")

        print(f"Media added (ID: {next_id})")

    def list_media(self):
        try:
            with open(self.media_file, "r") as f:
                for line in f:
                    cid, filename = line.strip().split("|")
                    print(f"[{cid}] {filename}")
        except FileNotFoundError:
            print("No media found.")
