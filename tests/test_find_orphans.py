
import unittest
import os
import shutil
import io
from contextlib import redirect_stdout
from skill.find_orphans import find_orphans

class TestFindOrphans(unittest.TestCase):

    def setUp(self):
        """Set up a temporary test environment."""
        self.test_dir = "temp_zettel_test_orphans"
        os.makedirs(self.test_dir, exist_ok=True)
        
        self.original_zettel_dir = "zettel"
        import skill.find_orphans
        skill.find_orphans.ZETTEL_DIR = self.test_dir

        # Create dummy files
        self.uid_orphan = "20250101000000"
        self.uid_linker = "20250101000001"
        self.uid_linked = "20250101000002"
        self.uid_connected = "20250101000003"
        self.uid_target = "20250101000004" # A target for links

        # 1. Orphan note (no links in or out)
        with open(os.path.join(self.test_dir, f"{self.uid_orphan}-orphan.md"), "w") as f:
            f.write("I am alone.")
        
        # 2. Note that only links out
        with open(os.path.join(self.test_dir, f"{self.uid_linker}-linker.md"), "w") as f:
            f.write(f"I link to [[{self.uid_target}]].")

        # 3. Note that only has incoming links
        with open(os.path.join(self.test_dir, f"{self.uid_linked}-linked.md"), "w") as f:
            f.write("I have a friend.")
        with open(os.path.join(self.test_dir, f"helper.md"), "w") as f:
            f.write(f"I link to [[{self.uid_linked}]].")

        # 4. A target note for other notes to link to
        with open(os.path.join(self.test_dir, f"{self.uid_target}-target.md"), "w") as f:
            f.write("I am a target.")


    def tearDown(self):
        """Clean up the test environment."""
        shutil.rmtree(self.test_dir)
        import skill.find_orphans
        skill.find_orphans.ZETTEL_DIR = self.original_zettel_dir

    def test_find_orphans_found(self):
        """Test that only the truly orphan note is found."""
        f = io.StringIO()
        with redirect_stdout(f):
            find_orphans()
        output = f.getvalue()

        self.assertIn("Found orphan notes", output)
        self.assertIn(f"{self.uid_orphan}-orphan.md", output)
        self.assertNotIn(f"{self.uid_linker}-linker.md", output)
        self.assertNotIn(f"{self.uid_linked}-linked.md", output)
        self.assertNotIn(f"{self.uid_target}-target.md", output)

    def test_find_orphans_not_found(self):
        """Test the case where no orphans exist."""
        # Create a link from the orphan to remove it from the orphan list
        with open(os.path.join(self.test_dir, f"{self.uid_orphan}-orphan.md"), "a") as f:
            f.write(f"Now I link to [[{self.uid_target}]].")

        f = io.StringIO()
        with redirect_stdout(f):
            find_orphans()
        output = f.getvalue()

        self.assertIn("No orphan notes found.", output)


if __name__ == '__main__':
    unittest.main()
