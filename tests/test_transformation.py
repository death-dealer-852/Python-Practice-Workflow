from src.transformation import (
    calculate_bonus
)

import pandas as pd


def test_calculate_bonus():

    df = pd.DataFrame(
        {
            "employee_id": [101],
            "name": ["John"],
            "department": ["IT"],
            "salary": [50000]
        }
    )

    result = calculate_bonus(df)

    assert result["bonus"][0] == 5000


def test_bonus_column_created():

    df = pd.DataFrame(
        {
            "employee_id": [101],
            "name": ["John"],
            "department": ["IT"],
            "salary": [60000]
        }
    )

    result = calculate_bonus(df)

    assert "bonus" in result.columns