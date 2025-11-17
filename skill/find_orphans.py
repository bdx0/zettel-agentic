
import os
import re
from typing import Set, Dict

ZETTEL_DIR = "zettel"

def find_orphans():
    """Finds notes that have no incoming or outgoing links."""
    if not os.path.isdir(ZETTEL_DIR):
        print(f"Error: Directory '{ZETTEL_DIR}' not found.")
        return

    all_uids: Set[str] = set()
    links: Dict[str, Set[str]] = {}  # Key: UID of note, Value: Set of UIDs it links to

    # Regex to find UIDs in filenames and links in content
    uid_regex = re.compile(r"(\d{14})")
    link_regex = re.compile(r"\[\[(\d{14})\]\]")

    # First pass: Get all UIDs and their outgoing links
    for filename in os.listdir(ZETTEL_DIR):
        if filename.endswith(".md"):
            match = uid_regex.match(filename)
            if not match:
                continue
            
            uid = match.group(1)
            all_uids.add(uid)
            links[uid] = set()

            filepath = os.path.join(ZETTEL_DIR, filename)
            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    content = f.read()
                    outgoing_links = set(link_regex.findall(content))
                    links[uid] = outgoing_links
            except IOError as e:
                print(f"Error reading file {filepath}: {e}")

    # Second pass: Determine which notes have incoming links
    notes_with_backlinks: Set[str] = set()
    for source_uid, target_uids in links.items():
        for target_uid in target_uids:
            notes_with_backlinks.add(target_uid)

    # Find orphans
    orphan_uids: Set[str] = set()
    for uid in all_uids:
        has_outgoing_links = len(links.get(uid, set())) > 0
        has_incoming_links = uid in notes_with_backlinks
        
        if not has_outgoing_links and not has_incoming_links:
            orphan_uids.add(uid)

    # Print results
    if orphan_uids:
        print("Found orphan notes (no incoming or outgoing links):")
        # Find the full filenames for the orphan UIDs
        for filename in os.listdir(ZETTEL_DIR):
            if any(orphan_uid in filename for orphan_uid in orphan_uids):
                 print(os.path.join(ZETTEL_DIR, filename))
    else:
        print("No orphan notes found.")

if __name__ == "__main__":
    find_orphans()
