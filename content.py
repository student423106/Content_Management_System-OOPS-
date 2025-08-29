from utils import generate_slug

class ContentManager:
    def __init__(self, content_file):
        self.content_file = content_file

    def menu(self):
        while True:
            print("\n===== CONTENT MENU =====")
            print("1. Add Content")
            print("2. List Content")
            print("3. Edit Content")
            print("4. Delete Content")
            print("5. Back")
            choice = input("Enter choice: ")

            if choice == "1":
                self.add_content()
            elif choice == "2":
                self.list_content()
            elif choice == "3":
                self.edit_content()
            elif choice == "4":
                self.delete_content()
            elif choice == "5":
                break
            else:
                print("Invalid choice.")

    def add_content(self):
        title = input("Title: ")
        body = input("Body: ")
        slug = generate_slug(title)

        # determine next id
        try:
            with open(self.content_file, "r") as f:
                lines = f.readlines()
            next_id = len(lines) + 1
        except FileNotFoundError:
            next_id = 1

        with open(self.content_file, "a") as f:
            f.write(f"{next_id}|{title}|{body}|draft|{slug}\n")

        print(f"Content added (ID: {next_id})")

    def list_content(self):
        try:
            with open(self.content_file, "r") as f:
                for line in f:
                    cid, title, body, status, slug = line.strip().split("|")
                    print(f"\nID: {cid}\nTitle: {title}\nBody: {body}\nStatus: {status}\nSlug: {slug}\n---")
        except FileNotFoundError:
            print("No content found.")

    def edit_content(self):
        cid = input("Enter content ID to edit: ")
        try:
            with open(self.content_file, "r") as f:
                lines = f.readlines()
        except FileNotFoundError:
            print("No content to edit.")
            return

        new_lines, found = [], False
        for line in lines:
            parts = line.strip().split("|")
            if parts[0] == cid:
                found = True
                print(f"Editing {parts[1]}")
                title = input("New Title: ")
                body = input("New Body: ")
                slug = generate_slug(title)
                new_lines.append(f"{cid}|{title}|{body}|draft|{slug}\n")
            else:
                new_lines.append(line)

        with open(self.content_file, "w") as f:
            f.writelines(new_lines)

        if found:
            print("Content updated!")
        else:
            print("Content not found.")

    def delete_content(self):
        cid = input("Enter content ID to delete: ")
        try:
            with open(self.content_file, "r") as f:
                lines = f.readlines()
        except FileNotFoundError:
            print("No content to delete.")
            return

        new_lines = [line for line in lines if not line.startswith(cid + "|")]

        with open(self.content_file, "w") as f:
            f.writelines(new_lines)

        print("Content deleted (if existed).")
