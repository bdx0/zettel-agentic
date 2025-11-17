
import os
import argparse

ZETTEL_DIR = "zettel"

def find_note(term: str):
    """Finds notes containing a specific term."""
    if not term:
        print("Error: A search term is required.")
        return

    if not os.path.isdir(ZETTEL_DIR):
        print(f"Error: Directory '{ZETTEL_DIR}' not found.")
        return

    found_files = []
    for filename in os.listdir(ZETTEL_DIR):
        if filename.endswith(".md"):
            filepath = os.path.join(ZETTEL_DIR, filename)
            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    if term.lower() in f.read().lower():
                        found_files.append(filepath)
            except IOError as e:
                print(f"Error reading file {filepath}: {e}")

    if found_files:
        print("Found matching notes:")
        for file in found_files:
            print(file)
    else:
        print("No matching notes found.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Find notes by content.")
    parser.add_argument("term", type=str, help="The term to search for.")
    args = parser.parse_args()

    find_note(args.term)
