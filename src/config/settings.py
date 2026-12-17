"""
Centralized configuration for the House Price Prediction System.
"""

from dataclasses import dataclass
from pathlib import Path




PROJECT_ROOT = Path(__file__).resolve().parents[2]


@dataclass(frozen=True)
class Settings:
    """
    Stores centralized project configuration.

    frozen=True prevents accidental modification
    of configuration attributes.
    """

    # Project information
    PROJECT_NAME: str = "House Price Prediction System"
    VERSION: str = "0.2.0"

    # Project root
    ROOT_DIR: Path = PROJECT_ROOT

    # Data directories
    DATA_DIR: Path = PROJECT_ROOT / "data"
    RAW_DATA_DIR: Path = PROJECT_ROOT / "data" / "raw"
    PROCESSED_DATA_DIR: Path = (
        PROJECT_ROOT / "data" / "processed"
    )
    EXTERNAL_DATA_DIR: Path = (
        PROJECT_ROOT / "data" / "external"
    )

    # Artifact directories
    ARTIFACTS_DIR: Path = PROJECT_ROOT / "artifacts"
    MODELS_DIR: Path = PROJECT_ROOT / "artifacts" / "models"
    METADATA_DIR: Path = (
        PROJECT_ROOT / "artifacts" / "metadata"
    )
    REPORTS_DIR: Path = (
        PROJECT_ROOT / "artifacts" / "reports"
    )

    # Other directories
    LOGS_DIR: Path = PROJECT_ROOT / "logs"
    TESTS_DIR: Path = PROJECT_ROOT / "tests"
    DOCS_DIR: Path = PROJECT_ROOT / "docs"

    # ML configuration
    RANDOM_STATE: int = 42

    # Logging configuration
    LOG_LEVEL: str = "INFO"
    LOG_FILE_NAME: str = "application.log"

    def ensure_directories(self) -> None:
        """
        Create required project directories if missing.

        Existing directories are preserved.
        """

        directories = [
            self.DATA_DIR,
            self.RAW_DATA_DIR,
            self.PROCESSED_DATA_DIR,
            self.EXTERNAL_DATA_DIR,
            self.ARTIFACTS_DIR,
            self.MODELS_DIR,
            self.METADATA_DIR,
            self.REPORTS_DIR,
            self.LOGS_DIR,
            self.TESTS_DIR,
            self.DOCS_DIR,
        ]

        for directory in directories:
            directory.mkdir(
                parents=True,
                exist_ok=True
            )




settings = Settings()