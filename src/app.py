from logger import setup_logger
from config import load_config
from util import read_employee_data

from validation import validate_all

from transformation import calculate_bonus

from report import generate_department_summary

from exceptions import (
    DataLoadError,
    ValidationError,
    TransformationError,
    ReportGenerationError
)
def run_pipeline():
    config = load_config()
    logging = setup_logger(
    config["log_file"]
    )
    logging.info("Pipeline Execution Started")

    try:

        logging.info("Reading Employee Data")

        employees = read_employee_data(
            config["input_file"]
        )

        logging.info("Employee Data Loaded Successfully")

        logging.info("Employee Validation Started")

        validate_all(employees)

        logging.info("Employee Validation Completed")

        logging.info("Bonus Calculation Started")

        employees = calculate_bonus(employees)

        logging.info("Bonus Calculation Completed")

        logging.info("Department Summary Generation Started")

        summary = generate_department_summary(
            employees
        )

        logging.info("Department Summary Generated Successfully")



    except ValidationError as e:

        logging.error(
            f"Validation Failed : {e}"
        )

        print("Validation Failed")

        print(e)

        raise

    except DataLoadError as e:

        logging.error(
            f"Data Load Failed : {e}"
        )

        print("Data Load Failed")

        print(e)

        raise

    except TransformationError as e:

        logging.error(
            f"Transformation Failed : {e}"
        )

        print("Transformation Failed")

        print(e)

        raise


    except ReportGenerationError as e:

        logging.error
        (
            f"Report Generation Failed : {e}"
        )

        print("Report Generation Failed")

        print(e)

        raise



    print("\nEmployees")

    print(employees)

    print("\nDepartment Summary")

    print(summary)

    logging.info("Exporting Employee Bonus File")

    employees.to_csv(
        config["output_file"],
        index=False
    )

    logging.info("Employee Bonus File Exported Successfully")

    logging.info("Pipeline Execution Completed Successfully")

if __name__ == "__main__":

    run_pipeline()