import argparse
from src.logger import setup_logger
from src.config import load_config
from src.util import read_employee_data

from src.validation import validate_all

from src.transformation import calculate_bonus

from src.report import generate_department_summary

from src.exceptions import (
    DataLoadError,
    ValidationError,
    TransformationError,
    ReportGenerationError
)

def get_arguments():
    parser = argparse.ArgumentParser(
        description="Employee ETL Pipeline"
    )

    parser.add_argument(
        "--input",
        help="Input employee CSV file"
    )

    parser.add_argument(
        "--output",
        help="Output employee CSV file"
    )

    return parser.parse_args()

def run_pipeline():
    config = load_config()

    args = get_arguments()

    if args.input:
        config["input_file"] = args.input

    if args.output:
        config["output_file"] = args.output
        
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