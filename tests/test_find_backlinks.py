
import unittest
import os
import shutil
import io
from contextlib import redirect_stdout
from skill.find_backlinks import find_backlinks

class TestFindBacklinks(unittest.TestCase):

    def setUp(self):
        """Set up a temporary test environment."""
        self.test_dir = "temp_zettel_test_backlinks"
        os.makedirs(self.test_dir, exist_ok=True)
        
        # Monkey patch the ZETTEL_DIR
        self.original_zettel_dir = "zettel"
        import skill.find_backlinks
        skill.find_backlinks.ZETTEL_DIR = self.test_dir

        # Create dummy files
        self.uid_a = "20250101000000"
        self.uid_b = "20250101000001"
        self.uid_c = "20250101000002"
        self.uid_d = "20250101000003"

        # Note A (the target)
        with open(os.path.join(self.test_dir, f"{self.uid_a}-note-a.md"), "w") as f:
            f.write("This is note A.")
        # Note B (links to A)
        with open(os.path.join(self.test_dir, f"{self.uid_b}-note-b.md"), "w") as f:
            f.write(f"This note links to [[{self.uid_a}]].")
        # Note C (also links to A)
        with open(os.path.join(self.test_dir, f"{self.uid_c}-note-c.md"), "w") as f:
            f.write(f"Another note linking to [[{self.uid_a}]].")
        # Note D (does not link to A)
        with open(os.path.join(self.test_dir, f"{self.uid_d}-note-d.md"), "w") as f:
            f.write("This note is independent.")

    def tearDown(self):
        """Clean up the test environment."""
        shutil.rmtree(self.test_dir)
        import skill.find_backlinks
        skill.find_backlinks.ZETTEL_DIR = self.original_zettel_dir

    def test_find_backlinks_found(self):
        """Test finding backlinks that exist."""
        f = io.StringIO()
        with redirect_stdout(f):
            find_backlinks(self.uid_a)
        output = f.getvalue()

        self.assertIn(f"{self.uid_b}-note-b.md", output)
        self.assertIn(f"{self.uid_c}-note-c.md", output)
        self.assertNotIn(f"{self.uid_d}-note-d.md", output)

    def test_find_backlinks_not_found(self):
        """Test searching for backlinks to a note that is not linked."""
        f = io.StringIO()
        with redirect_stdout(f):
            find_backlinks(self.uid_d)
        output = f.getvalue()

        self.assertIn(f"No backlinks found for UID {self.uid_d}", output)

if __name__ == '__main__':
    unittest.main()
