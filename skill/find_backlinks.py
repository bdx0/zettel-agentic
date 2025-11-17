
import os
import argparse

ZETTEL_DIR = "zettel"

def find_backlinks(uid: str):
    """Finds all notes that link to a specific UID."""
    if not uid:
        print("Error: A UID is required.")
        return

    if not os.path.isdir(ZETTEL_DIR):
        print(f"Error: Directory '{ZETTEL_DIR}' not found.")
        return

    search_pattern = f"[[{uid}]]"
    found_files = []

    for filename in os.listdir(ZETTEL_DIR):
        if filename.endswith(".md"):
            filepath = os.path.join(ZETTEL_DIR, filename)
            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    if search_pattern in f.read():
                        found_files.append(filepath)
            except IOError as e:
                print(f"Error reading file {filepath}: {e}")

    if found_files:
        print(f"Found backlinks for UID {uid} in:")
        for file in found_files:
            print(file)
    else:
        print(f"No backlinks found for UID {uid}.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Find backlinks for a Zettelkasten note.")
    parser.add_argument("uid", type=str, help="The UID of the note to find backlinks for (e.g., 20251116103000).")
    args = parser.parse_args()

    find_backlinks(args.uid)
