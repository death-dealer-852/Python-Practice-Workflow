from src.exceptions import ReportGenerationError

def generate_department_summary(df):

    try:

        summary = (
            df.groupby("department")
              .agg(
                  employee_count=("employee_id", "count"),
                  total_salary=("salary", "sum"),
                  total_bonus=("bonus", "sum")
              )
        )

        return summary

    except Exception as e:

        raise ReportGenerationError(
            f"Report generation failed: {e}"
        )