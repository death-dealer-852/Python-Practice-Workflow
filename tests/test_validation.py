from src.validation import (
    validate_salary,
    validate_missing_salary,
    validate_duplicate_employee,
    validate_department,
    validate_name,
    validate_missing_department
)

import pandas as pd


def test_validate_salary_valid_data():

    df = pd.DataFrame(
        {
            "employee_id": [101],
            "name": ["John"],
            "department": ["IT"],
            "salary": [50000]
        }
    )

    result = validate_salary(df)

    assert result is None


def test_validate_salary_negative_value():

    df = pd.DataFrame(
        {
            "employee_id": [101],
            "name": ["John"],
            "department": ["IT"],
            "salary": [-5000]
        }
    )

    result = validate_salary(df)

    assert "INVALID SALARY FOUND" in result


def test_validate_duplicate_employee():

    df = pd.DataFrame(
        {
            "employee_id": [101, 102, 102],
            "name": ["John", "Mary", "Mary"],
            "department": ["IT", "HR", "HR"],
            "salary": [50000, 60000, 60000]
        }
    )

    result = validate_duplicate_employee(df)

    assert "DUPLICATE EMPLOYEE RECORDS FOUND" in result


def test_validate_missing_salary():

    df = pd.DataFrame(
        {
            "employee_id": [101],
            "name": ["John"],
            "department": ["IT"],
            "salary": [None]
        }
    )

    result = validate_missing_salary(df)

    assert result == "Salary contains null values."


def test_validate_department():

    df = pd.DataFrame(
        {
            "employee_id": [101],
            "name": ["John"],
            "department": ["Unknown"],
            "salary": [50000]
        }
    )

    result = validate_department(df)

    assert "INVALID DEPARTMENT FOUND" in result


def test_validate_name():

    df = pd.DataFrame(
        {
            "employee_id": [101],
            "name": [None],
            "department": ["IT"],
            "salary": [50000]
        }
    )

    result = validate_name(df)

    assert "MISSING EMPLOYEE NAME FOUND" in result


def test_validate_missing_department():

    df = pd.DataFrame(
        {
            "employee_id": [101],
            "name": ["John"],
            "department": [None],
            "salary": [50000]
        }
    )

    result = validate_missing_department(df)

    assert "MISSING DEPARTMENT FOUND" in result