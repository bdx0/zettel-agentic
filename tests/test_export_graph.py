
import unittest
import os
import shutil
import json
from skill.export_graph import export_graph

class TestExportGraph(unittest.TestCase):

    def setUp(self):
        """Set up a temporary test environment."""
        self.test_dir = "temp_zettel_test_graph"
        os.makedirs(self.test_dir, exist_ok=True)
        
        self.output_file = "temp_graph.json"

        # Monkey patch the ZETTEL_DIR and OUTPUT_FILE
        self.original_zettel_dir = "zettel"
        self.original_output_file = "zettelkasten_graph.json"
        import skill.export_graph
        skill.export_graph.ZETTEL_DIR = self.test_dir
        skill.export_graph.OUTPUT_FILE = self.output_file

        # Create dummy files
        self.uid1 = "20250101000001"
        self.uid2 = "20250101000002"
        with open(os.path.join(self.test_dir, f"{self.uid1}-note-one.md"), "w") as f:
            f.write(f"---\ntitle: Note One\n---\nLinks to [[{self.uid2}]].")
        with open(os.path.join(self.test_dir, f"{self.uid2}-note-two.md"), "w") as f:
            f.write("---\ntitle: Note Two\n---\nNo links.")

    def tearDown(self):
        """Clean up the test environment."""
        shutil.rmtree(self.test_dir)
        if os.path.exists(self.output_file):
            os.remove(self.output_file)
            
        import skill.export_graph
        skill.export_graph.ZETTEL_DIR = self.original_zettel_dir
        skill.export_graph.OUTPUT_FILE = self.original_output_file

    def test_export_graph_content(self):
        """Test the content of the exported JSON graph."""
        export_graph()

        self.assertTrue(os.path.exists(self.output_file))

        with open(self.output_file, "r") as f:
            data = json.load(f)

        # Check nodes
        self.assertEqual(len(data["nodes"]), 2)
        node_ids = {node["id"] for node in data["nodes"]}
        self.assertIn(self.uid1, node_ids)
        self.assertIn(self.uid2, node_ids)
        
        # Check labels (titles)
        node_labels = {node["label"] for node in data["nodes"]}
        self.assertIn("Note One", node_labels)
        self.assertIn("Note Two", node_labels)

        # Check edges
        self.assertEqual(len(data["edges"]), 1)
        edge = data["edges"][0]
        self.assertEqual(edge["from"], self.uid1)
        self.assertEqual(edge["to"], self.uid2)

if __name__ == '__main__':
    unittest.main()
