from src.validation import validate_all

from src.transformation import calculate_bonus

from src.report import generate_department_summary

from src.util import read_employee_data

from src.exceptions import ValidationError

import pytest


def test_pipeline_e2e_positive():

    employees = read_employee_data(
        "data/employees_valid.csv"
    )

    validate_all(employees)

    employees = calculate_bonus(
        employees
    )

    summary = generate_department_summary(
        employees
    )

    assert len(employees) > 0

    assert len(summary) > 0

    assert "bonus" in employees

def test_pipeline_e2e_negative():

    employees = read_employee_data(
        "data/employees_invalid.csv"
    )

    with pytest.raises(
        ValidationError
    ):

        validate_all(employees)


