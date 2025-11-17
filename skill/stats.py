import os
import re
import yaml
from collections import Counter

ZETTEL_DIR = "zettel"

def get_stats():
    """Calculates and displays statistics about the Zettelkasten."""
    if not os.path.isdir(ZETTEL_DIR):
        print(f"Error: Directory '{ZETTEL_DIR}' not found.")
        return

    note_count = 0
    link_count = 0
    all_tags = []
    
    link_regex = re.compile(r"[[](\\d{14})[]]")

    for filename in os.listdir(ZETTEL_DIR):
        if not filename.endswith(".md"):
            continue
        
        note_count += 1
        filepath = os.path.join(ZETTEL_DIR, filename)

        try:
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()

                # Count links
                links_in_file = link_regex.findall(content)
                link_count += len(links_in_file)

                # Parse tags from YAML frontmatter
                if content.startswith("---"):
                    parts = content.split("---", 2)
                    if len(parts) > 1:
                        frontmatter = yaml.safe_load(parts[1])
                        if frontmatter and 'tags' in frontmatter and isinstance(frontmatter['tags'], list):
                            all_tags.extend(frontmatter['tags'])
        except (IOError, yaml.YAMLError) as e:
            print(f"Error processing file {filepath}: {e}")

    tag_counts = Counter(all_tags)

    print("--- Zettelkasten Statistics ---")
    print(f"Total Notes: {note_count}")
    print(f"Total Links: {link_count}")
    print("\n--- Top 5 Tags ---")
    
    if not tag_counts:
        print("No tags found.")
    else:
        for tag, count in tag_counts.most_common(5):
            print(f"- {tag}: {count} times")
    
    print("---------------------------")


if __name__ == "__main__":
    get_stats()
