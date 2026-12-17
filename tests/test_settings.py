"""
Tests for centralized project settings.
"""

import unittest
from pathlib import Path

from src.config import settings, Settings
from src.utils.exceptions import (
    ProjectError,
    DataLoadingError,
    DataValidationError,
)


class TestSettings(unittest.TestCase):

    def test_project_name(self):
        self.assertEqual(
            settings.PROJECT_NAME,
            "House Price Prediction System"
        )

    def test_project_version(self):
        self.assertEqual(
            settings.VERSION,
            "0.2.0"
        )

    def test_root_directory_exists(self):
        self.assertTrue(
            settings.ROOT_DIR.exists()
        )

    def test_directory_paths_are_path_objects(self):
        self.assertIsInstance(
            settings.DATA_DIR,
            Path
        )

    def test_random_state(self):
        self.assertEqual(
            settings.RANDOM_STATE,
            42
        )

    def test_configuration_is_immutable(self):
        with self.assertRaises(AttributeError):
            settings.VERSION = "1.0.0"

    def test_directory_creation(self):
        settings.ensure_directories()

        self.assertTrue(
            settings.RAW_DATA_DIR.exists()
        )

        self.assertTrue(
            settings.MODELS_DIR.exists()
        )

        self.assertTrue(
            settings.LOGS_DIR.exists()
        )

    def test_custom_exception_inheritance(self):

        self.assertTrue(
            issubclass(
                DataLoadingError,
                ProjectError
            )
        )

        self.assertTrue(
            issubclass(
                DataValidationError,
                ProjectError
            )
        )


if __name__ == "__main__":
    unittest.main()