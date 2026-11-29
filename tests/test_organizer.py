import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from io import StringIO

import organizer


class TestSmartFileOrganizer(unittest.TestCase):

    def test_scan_directory(self):
        """Test that scanning finds files but ignores subdirectories."""
        with tempfile.TemporaryDirectory() as temp_dir:
            directory = Path(temp_dir)

            (directory / "homework.pdf").touch()
            (directory / "photo.png").touch()
            (directory / "subfolder").mkdir()

            files = organizer.scan_directory(directory)

            self.assertEqual(len(files), 2)

    def test_scan_invalid_directory(self):
        """Test that scanning a nonexistent directory raises ValueError."""
        with self.assertRaises(ValueError):
            organizer.scan_directory("nonexistent_folder_12345")

    def test_scan_file_instead_of_directory(self):
        """Test that passing a file instead of a directory raises ValueError."""
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "homework.txt"
            file_path.touch()

            with self.assertRaises(ValueError):
                organizer.scan_directory(file_path)

    def test_categorize_file(self):
        """Test that files are assigned to the correct categories."""
        self.assertEqual(
            organizer.categorize_file(Path("homework.PDF")),
            "Documents"
        )

        self.assertEqual(
            organizer.categorize_file(Path("photo.png")),
            "Images"
        )

        self.assertEqual(
            organizer.categorize_file(Path("song.mp3")),
            "Music"
        )

        self.assertEqual(
            organizer.categorize_file(Path("installer.exe")),
            "Executable"
        )

        self.assertEqual(
            organizer.categorize_file(Path("unknown.xyz")),
            "Other"
        )

    def test_load_config(self):
        """Test that configuration is loaded from a JSON file."""
        config_data = {
            "categories": {
                "Documents": [".pdf"]
            },
            "other_category": "Other",
            "ask_confirmation": True
        }

        with tempfile.TemporaryDirectory() as temp_dir:
            config_path = Path(temp_dir) / "config.json"

            with open(config_path, "w") as config_file:
                json.dump(config_data, config_file)

            with patch.object(organizer, "CONFIG_PATH", config_path):
                loaded_config = organizer.load_config()

            self.assertEqual(loaded_config, config_data)

    def test_get_unique_destination(self):
        """Test that duplicate filenames receive a unique name."""
        with tempfile.TemporaryDirectory() as temp_dir:
            directory = Path(temp_dir)

            (directory / "homework.pdf").touch()

            result = organizer.get_unique_destination(
                directory,
                "homework.pdf"
            )

            self.assertEqual(result, directory / "homework_1.pdf")

    def test_move_file(self):
        """Test that a file is moved into its category folder."""
        with tempfile.TemporaryDirectory() as temp_dir:
            directory = Path(temp_dir)

            source = directory / "homework.pdf"
            source.touch()

            organizer.move_file(source, "Documents", directory)

            destination = directory / "Documents" / "homework.pdf"

            self.assertTrue(destination.exists())
            self.assertFalse(source.exists())

    def test_organize_files(self):
        """Test file organization and category counts."""
        with tempfile.TemporaryDirectory() as temp_dir:
            directory = Path(temp_dir)

            pdf_file = directory / "homework.pdf"
            png_file = directory / "photo.png"
            unknown_file = directory / "unknown.xyz"

            pdf_file.touch()
            png_file.touch()
            unknown_file.touch()

            files = [pdf_file, png_file, unknown_file]

            counts = organizer.organize_files(files, directory)

            self.assertEqual(counts["Documents"], 1)
            self.assertEqual(counts["Images"], 1)
            self.assertEqual(counts["Other"], 1)

    def test_preview_organization(self):
        """Test that preview displays planned file movements."""
        with tempfile.TemporaryDirectory() as temp_dir:
            directory = Path(temp_dir)

            file_path = directory / "homework.pdf"
            file_path.touch()

            with patch("sys.stdout", new_callable=StringIO) as output:
                organizer.preview_organization([file_path], directory)

            expected_target = Path("Documents") / "homework.pdf"

            self.assertIn(
                f"homework.pdf -> {expected_target}",
                output.getvalue()
            )

    def test_confirm_action_yes(self):
        """Test that confirmation returns True for yes."""
        with patch("builtins.input", return_value="y"):
            self.assertTrue(organizer.confirm_action())

    def test_confirm_action_no(self):
        """Test that confirmation returns False for no."""
        with patch("builtins.input", return_value="n"):
            self.assertFalse(organizer.confirm_action())

    def test_display_report(self):
        """Test that the organization report displays correct counts."""
        counts = {
            "Documents": 2,
            "Images": 1
        }

        with patch("sys.stdout", new_callable=StringIO) as output:
            organizer.display_report(counts)

        report = output.getvalue()

        self.assertIn("Files organized: 3", report)
        self.assertIn("Documents: 2", report)
        self.assertIn("Images: 1", report)

    def test_normalize_extension(self):
        """Test that extensions are formatted to lowercase with a leading dot."""
        self.assertEqual(organizer.normalize_extension("PY"), ".py")
        self.assertEqual(organizer.normalize_extension(" .txt "), ".txt")

        with self.assertRaises(ValueError):
            organizer.normalize_extension("   ")

    def test_add_and_remove_extension(self):
        """Test adding and removing extensions updates configuration."""
        test_categories = {"Documents": [".pdf"]}
        test_config = {
            "categories": test_categories,
            "other_category": "Other",
            "ask_confirmation": True
        }

        with tempfile.TemporaryDirectory() as temp_dir:
            config_path = Path(temp_dir) / "config.json"

            with patch.object(organizer, "CONFIG_PATH", config_path), \
                 patch.object(organizer, "CONFIG", test_config), \
                 patch.object(organizer, "CATEGORIES", test_categories):
                added = organizer.add_extension_to_category("Code", "PY")
                self.assertEqual(added, ".py")
                self.assertIn(".py", test_categories["Code"])

                removed = organizer.remove_extension_from_category("Code", ".py")
                self.assertEqual(removed, ".py")
                self.assertNotIn(".py", test_categories["Code"])

if __name__ == "__main__":
    unittest.main()
