
import os
import re
import json
import yaml

ZETTEL_DIR = "zettel"
OUTPUT_FILE = "zettelkasten_graph.json"

def export_graph():
    """Exports the Zettelkasten link structure as a JSON graph."""
    if not os.path.isdir(ZETTEL_DIR):
        print(f"Error: Directory '{ZETTEL_DIR}' not found.")
        return

    nodes = []
    edges = []

    uid_regex = re.compile(r"(\d{14})")
    link_regex = re.compile(r"\[\[(\d{14})\]\]")

    for filename in os.listdir(ZETTEL_DIR):
        if not filename.endswith(".md"):
            continue

        match = uid_regex.match(filename)
        if not match:
            continue
        
        source_uid = match.group(1)
        filepath = os.path.join(ZETTEL_DIR, filename)
        
        title = source_uid # Default title is UID

        try:
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()

                # Get title from YAML frontmatter
                if content.startswith("---"):
                    parts = content.split("---", 2)
                    if len(parts) > 1:
                        frontmatter = yaml.safe_load(parts[1])
                        if frontmatter and 'title' in frontmatter:
                            title = frontmatter['title']
                
                # Add node
                nodes.append({"id": source_uid, "label": title})

                # Find and add edges
                target_uids = link_regex.findall(content)
                for target_uid in target_uids:
                    edges.append({"from": source_uid, "to": target_uid})

        except (IOError, yaml.YAMLError) as e:
            print(f"Error processing file {filepath}: {e}")

    graph_data = {"nodes": nodes, "edges": edges}

    try:
        with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
            json.dump(graph_data, f, indent=2, ensure_ascii=False)
        print(f"Successfully exported graph data to {OUTPUT_FILE}")
    except IOError as e:
        print(f"Error writing to output file: {e}")

if __name__ == "__main__":
    export_graph()
