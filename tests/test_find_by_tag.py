
import unittest
import os
import shutil
import io
from contextlib import redirect_stdout
from skill.find_by_tag import find_by_tag

class TestFindByTag(unittest.TestCase):

    def setUp(self):
        """Set up a temporary test environment."""
        self.test_dir = "temp_zettel_test_tags"
        os.makedirs(self.test_dir, exist_ok=True)
        
        self.original_zettel_dir = "zettel"
        import skill.find_by_tag
        skill.find_by_tag.ZETTEL_DIR = self.test_dir

        # Create dummy files with YAML frontmatter
        with open(os.path.join(self.test_dir, "note1.md"), "w") as f:
            f.write("---\ntitle: Note 1
tags: [python, programming]
---\nContent.")
        with open(os.path.join(self.test_dir, "note2.md"), "w") as f:
            f.write("---\ntitle: Note 2
tags: [java, programming]
---\nContent.")
        with open(os.path.join(self.test_dir, "note3.md"), "w") as f:
            f.write("---\ntitle: Note 3
tags: [python, data-science]
---\nContent.")

    def tearDown(self):
        """Clean up the test environment."""
        shutil.rmtree(self.test_dir)
        import skill.find_by_tag
        skill.find_by_tag.ZETTEL_DIR = self.original_zettel_dir

    def test_find_by_tag_found(self):
        """Test finding notes by a tag that exists."""
        f = io.StringIO()
        with redirect_stdout(f):
            find_by_tag("python")
        output = f.getvalue()

        self.assertIn("note1.md", output)
        self.assertIn("note3.md", output)
        self.assertNotIn("note2.md", output)

    def test_find_by_tag_not_found(self):
        """Test searching for a tag that does not exist."""
        f = io.StringIO()
        with redirect_stdout(f):
            find_by_tag("ruby")
        output = f.getvalue()

        self.assertIn("No notes found with tag 'ruby'", output)

if __name__ == '__main__':
    unittest.main()
