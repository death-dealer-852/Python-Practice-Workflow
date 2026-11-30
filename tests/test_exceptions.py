from src.validation import validate_all
from src.exceptions import ValidationError
from src.util import read_employee_data
from src.exceptions import DataLoadError
from src.transformation import calculate_bonus
from src.report import generate_department_summary
from src.exceptions import (
    TransformationError,
    ReportGenerationError
)

import pytest

import pandas as pd


def test_validation_error():

    df = pd.DataFrame(
        {
            "employee_id": [101],
            "name": ["John"],
            "department": ["IT"],
            "salary": [-5000]
        }
    )

    with pytest.raises(
        ValidationError
    ):

        validate_all(df)



def test_data_load_error():

    with pytest.raises(
        DataLoadError
    ):

        read_employee_data(
            "data/file_does_not_exist.csv"
        )

def test_transformation_error():

    df = pd.DataFrame(
        {
            "employee_id": [101],
            "name": ["John"],
            "department": ["IT"]
        }
    )

    with pytest.raises(
        TransformationError
    ):

        calculate_bonus(df)


def test_report_generation_error():

    df = pd.DataFrame(
        {
            "employee_id": [101],
            "salary": [50000],
            "bonus": [5000]
        }
    )

    with pytest.raises(
        ReportGenerationError
    ):

        generate_department_summary(df)