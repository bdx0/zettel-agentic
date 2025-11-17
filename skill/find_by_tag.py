
import os
import argparse
import yaml

ZETTEL_DIR = "zettel"

def find_by_tag(tag: str):
    """Finds notes associated with a specific tag."""
    if not tag:
        print("Error: A tag is required.")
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
                    content = f.read()
                    # Separate YAML frontmatter from content
                    if content.startswith("---"):
                        parts = content.split("---", 2)
                        if len(parts) > 1:
                            frontmatter = yaml.safe_load(parts[1])
                            if frontmatter and 'tags' in frontmatter and isinstance(frontmatter['tags'], list):
                                if tag in frontmatter['tags']:
                                    found_files.append(filepath)
            except (IOError, yaml.YAMLError) as e:
                print(f"Error processing file {filepath}: {e}")

    if found_files:
        print(f"Found notes with tag '{tag}':")
        for file in found_files:
            print(file)
    else:
        print(f"No notes found with tag '{tag}'.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Find Zettelkasten notes by tag.")
    parser.add_argument("tag", type=str, help="The tag to search for.")
    args = parser.parse_args()

    find_by_tag(args.tag)
