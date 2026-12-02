import pandas as pd
from src.exceptions import DataLoadError

def add_numbers(a, b):
    return a + b


def read_employee_data(file_path):

    try:

        df = pd.read_csv(file_path)

        return df

    except Exception as e:

        raise DataLoadError(
            f"Failed to load data: {e}"
        )