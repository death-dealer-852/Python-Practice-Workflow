from src.exceptions import TransformationError

def calculate_bonus(df):

    try:

        df["bonus"] = df["salary"] * 0.10

        return df

    except Exception as e:

        raise TransformationError(
            f"Bonus calculation failed: {e}"
        )