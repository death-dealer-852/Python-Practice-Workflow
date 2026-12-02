from src.exceptions import ValidationError
def validate_salary(df):

    invalid_rows = df[df["salary"] <= 0]

    if len(invalid_rows) > 0:

        return f"""
        {'=' * 50}
        INVALID SALARY FOUND
        {'=' * 50}

        {invalid_rows}

        Total Invalid Rows:
        {len(invalid_rows)}
        """
    return None

def validate_missing_salary(df):

    if df["salary"].isnull().any():

        return "Salary contains null values."

    return None

def validate_duplicate_employee(df):

    if df["employee_id"].duplicated().any():
        duplicate_rows = df[
            df["employee_id"].duplicated(
                keep=False
            )
        ]

        if len(duplicate_rows) > 0:

            return f"""
            {'=' * 50}
            DUPLICATE EMPLOYEE RECORDS FOUND
            {'=' * 50}

            {duplicate_rows}

            Total Duplicate Records:
            {len(duplicate_rows)}
            """

    return None

def validate_department(df):

    valid_departments = [
        "IT",
        "HR",
        "Finance"
    ]

    invalid = df[
        ~df["department"].isin(valid_departments)
    ]

    if len(invalid) > 0:
        return f"""
        {'=' * 50}
        INVALID DEPARTMENT FOUND
        {'=' * 50}

        {invalid}

        Total Invalid Departments:
        {len(invalid)}
        """
    return None


def validate_name(df):

    invalid_rows = df[
        df["name"].isnull()
    ]

    if len(invalid_rows) > 0:

        return f"""
{'=' * 50}
MISSING EMPLOYEE NAME FOUND
{'=' * 50}

{invalid_rows}

Total Missing Names:
{len(invalid_rows)}
"""

    return None


def validate_missing_department(df):

    invalid_rows = df[
        df["department"].isnull()
    ]

    if len(invalid_rows) > 0:

        return f"""
{'=' * 50}
MISSING DEPARTMENT FOUND
{'=' * 50}

{invalid_rows}

Total Missing Departments:
{len(invalid_rows)}
"""

    return None




def validate_all(df):

    errors = []

    validations = [
        validate_salary,
        validate_missing_salary,
        validate_duplicate_employee,
        validate_department,
        validate_name,
        validate_missing_department
    ]

    for validation in validations:

        result = validation(df)

        if result:
            errors.append(result)

    if errors:

       raise ValidationError(
            "\n" +
            "=" * 60 +
            "\nVALIDATION FAILED\n" +
            "=" * 60 +
            "\n\n" +
            "\n\n".join(errors)
            )

    return True

