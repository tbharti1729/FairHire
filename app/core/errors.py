"""Custom exception classes for FairHire."""


class DatasetNotLoadedError(Exception):
    """Raised when dataset is not loaded."""
    pass


class DatasetValidationError(Exception):
    """Raised when dataset validation fails."""
    pass


class ModelTrainingError(Exception):
    """Raised when model training fails."""
    pass

