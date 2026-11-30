from src.validation import validate_all

from src.transformation import calculate_bonus

from src.report import generate_department_summary

import pandas as pd


def test_complete_pipeline():

    df = pd.DataFrame(
        {
            "employee_id": [101, 102],
            "name": [
                "John",
                "Mary"
            ],
            "department": [
                "IT",
                "HR"
            ],
            "salary": [
                50000,
                60000
            ]
        }
    )

    validate_all(df)

    transformed_df = calculate_bonus(df)

    summary = generate_department_summary(
        transformed_df
    )

    assert transformed_df is not None

    assert summary is not None

    assert len(summary) > 0