class ValidationError(Exception):
    """
    Raised when validation fails.
    """
    pass


class DataLoadError(Exception):
    """
    Raised when data loading fails.
    """
    pass


class TransformationError(Exception):
    """
    Raised when transformation fails.
    """
    pass


class ReportGenerationError(Exception):
    """
    Raised when report generation fails.
    """
    pass