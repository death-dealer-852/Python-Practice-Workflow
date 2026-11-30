from src.util import (
    add_numbers,
    read_employee_data
)

import pandas as pd


def test_add_numbers():

    result = add_numbers(
        10,
        20
    )

    assert result == 30


def test_read_employee_data():

    df = read_employee_data(
        "data/employees_valid.csv"
    )

    assert isinstance(
        df,
        pd.DataFrame
    )

    assert len(df) > 0