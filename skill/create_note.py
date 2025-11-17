
import os
import argparse
from datetime import datetime

ZETTEL_DIR = "zettel"

def create_note(title: str):
    """Creates a new zettel note."""
    if not title:
        print("Error: A title is required.")
        return

    # Ensure the zettel directory exists
    os.makedirs(ZETTEL_DIR, exist_ok=True)

    # Generate UID from timestamp
    uid = datetime.now().strftime("%Y%m%d%H%M%S")

    # Sanitize title for filename
    sanitized_title = title.lower().replace(" ", "-")
    sanitized_title = "".join(c for c in sanitized_title if c.isalnum() or c == '-')

    filename = f"{uid}-{sanitized_title}.md"
    filepath = os.path.join(ZETTEL_DIR, filename)

    # Create file with template
    template = f"""---
title: {title}
tags: []
source: ""
---

Nội dung ghi chú...

### Liên kết

- 
"""
    try:
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(template)
        print(f"Created new zettel: {filepath}")
    except IOError as e:
        print(f"Error creating file: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Create a new Zettelkasten note.")
    parser.add_argument("title", type=str, help="The title of the note.")
    args = parser.parse_args()
    
    create_note(args.title)
