
import unittest
import os
import shutil
import io
from contextlib import redirect_stdout
from skill.find_note import find_note

class TestFindNote(unittest.TestCase):

    def setUp(self):
        """Set up a temporary test environment."""
        self.test_dir = "temp_zettel_test_find"
        os.makedirs(self.test_dir, exist_ok=True)
        
        # Monkey patch the ZETTEL_DIR
        self.original_zettel_dir = "zettel"
        import skill.find_note
        skill.find_note.ZETTEL_DIR = self.test_dir

        # Create dummy files
        with open(os.path.join(self.test_dir, "note1.md"), "w") as f:
            f.write("This note is about Python.")
        with open(os.path.join(self.test_dir, "note2.md"), "w") as f:
            f.write("This note is about Java.")
        with open(os.path.join(self.test_dir, "note3.md"), "w") as f:
            f.write("A note on PYTHON programming.")

    def tearDown(self):
        """Clean up the test environment."""
        shutil.rmtree(self.test_dir)
        import skill.find_note
        skill.find_note.ZETTEL_DIR = self.original_zettel_dir

    def test_find_note_found(self):
        """Test finding a note that exists."""
        search_term = "Python"
        
        f = io.StringIO()
        with redirect_stdout(f):
            find_note(search_term)
        output = f.getvalue()

        self.assertIn("note1.md", output)
        self.assertIn("note3.md", output)
        self.assertNotIn("note2.md", output)

    def test_find_note_not_found(self):
        """Test searching for a term that does not exist."""
        search_term = "Ruby"

        f = io.StringIO()
        with redirect_stdout(f):
            find_note(search_term)
        output = f.getvalue()

        self.assertIn("No matching notes found.", output)

if __name__ == '__main__':
    unittest.main()
