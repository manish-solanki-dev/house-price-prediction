"""
Custom exceptions for the project.
"""


class ProjectError(Exception):
    """
    Base exception for project-related errors.
    """

    pass


class DataLoadingError(ProjectError):
    """
    Raised when dataset loading fails.
    """

    pass


class DataValidationError(ProjectError):
    """
    Raised when dataset validation fails.
    """

    pass


class PreprocessingError(ProjectError):
    """
    Raised when data preprocessing fails.
    """

    pass


class ModelTrainingError(ProjectError):
    """
    Raised when model training fails.
    """

    pass


class ModelPredictionError(ProjectError):
    """
    Raised when prediction fails.
    """

    pass


class ModelPersistenceError(ProjectError):
    """
    Raised when saving or loading a model fails.
    """

    pass


class ConfigurationError(ProjectError):
    """
    Raised when project configuration is invalid.
    """

    pass