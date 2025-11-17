
import unittest
import os
import shutil
from datetime import datetime
from skill.create_note import create_note

class TestCreateNote(unittest.TestCase):

    def setUp(self):
        """Set up a temporary test environment."""
        self.test_dir = "temp_zettel_test"
        # Monkey patch the ZETTEL_DIR to use our temp directory
        self.original_zettel_dir = "zettel"
        import skill.create_note
        skill.create_note.ZETTEL_DIR = self.test_dir

    def tearDown(self):
        """Clean up the test environment."""
        if os.path.exists(self.test_dir):
            shutil.rmtree(self.test_dir)
        # Restore original ZETTEL_DIR
        import skill.create_note
        skill.create_note.ZETTEL_DIR = self.original_zettel_dir

    def test_create_note_success(self):
        """Test successful creation of a new note."""
        title = "My Test Note"
        create_note(title)

        # Check if the directory was created
        self.assertTrue(os.path.isdir(self.test_dir))

        # Check if a file was created
        files = os.listdir(self.test_dir)
        self.assertEqual(len(files), 1)

        # Check filename format
        filename = files[0]
        self.assertTrue(filename.endswith("-my-test-note.md"))
        
        # Check content
        filepath = os.path.join(self.test_dir, filename)
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
            self.assertIn(f"title: {title}", content)
            self.assertIn("tags: []", content)

if __name__ == '__main__':
    unittest.main()
