from src.report import (
    generate_department_summary
)

import pandas as pd


def test_generate_department_summary():

    df = pd.DataFrame(
        {
            "employee_id": [101, 102],
            "department": ["IT", "IT"],
            "salary": [50000, 60000],
            "bonus": [5000, 6000]
        }
    )

    result = generate_department_summary(df)

    assert result.loc["IT", "employee_count"] == 2


def test_total_salary():

    df = pd.DataFrame(
        {
            "employee_id": [101, 102],
            "department": ["IT", "IT"],
            "salary": [50000, 60000],
            "bonus": [5000, 6000]
        }
    )

    result = generate_department_summary(df)

    assert result.loc["IT", "total_salary"] == 110000


def test_total_bonus():

    df = pd.DataFrame(
        {
            "employee_id": [101, 102],
            "department": ["IT", "IT"],
            "salary": [50000, 60000],
            "bonus": [5000, 6000]
        }
    )

    result = generate_department_summary(df)

    assert result.loc["IT", "total_bonus"] == 11000