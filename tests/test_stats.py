import unittest
import os
import shutil
import io
from contextlib import redirect_stdout
from skill.stats import get_stats

class TestStats(unittest.TestCase):

    def setUp(self):
        """Set up a temporary test environment."""
        self.test_dir = "temp_zettel_test_stats"
        os.makedirs(self.test_dir, exist_ok=True)
        
        self.original_zettel_dir = "zettel"
        import skill.stats
        skill.stats.ZETTEL_DIR = self.test_dir

        # Create dummy files
        with open(os.path.join(self.test_dir, "note1.md"), "w") as f:
            f.write("---\ntags: [python, code]\n---\nLink to [[20250101000002]].")
        with open(os.path.join(self.test_dir, "note2.md"), "w") as f:
            f.write("---\ntags: [python, data]\n---\nLink to [[20250101000003]].")
        with open(os.path.join(self.test_dir, "note3.md"), "w") as f:
            f.write("---\ntags: [java, code]\n---\nTwo links [[20250101000001]] and [[20250101000002]].")
        # A file without tags or links
        with open(os.path.join(self.test_dir, "note4.md"), "w") as f:
            f.write("---\ntitle: No tags\n---\nNo content of interest.")

    def tearDown(self):
        """Clean up the test environment."""
        shutil.rmtree(self.test_dir)
        import skill.stats
        skill.stats.ZETTEL_DIR = self.original_zettel_dir

    def test_get_stats(self):
        """Test the statistics calculation."""
        f = io.StringIO()
        with redirect_stdout(f):
            get_stats()
        output = f.getvalue()

        self.assertIn("Total Notes: 4", output)
        self.assertIn("Total Links: 4", output)
        self.assertIn("- python: 2 times", output)
        self.assertIn("- code: 2 times", output)
        self.assertIn("- java: 1 time", output)
        self.assertIn("- data: 1 time", output)

if __name__ == '__main__':
    unittest.main()
