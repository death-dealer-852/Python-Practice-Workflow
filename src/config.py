import os
import yaml

from dotenv import load_dotenv


def load_config():

    load_dotenv()

    with open(
        "config.yaml",
        "r"
    ) as file:

        config = yaml.safe_load(
            file
        )

    config["input_file"] = os.getenv(
        "INPUT_FILE",
        config["input_file"]
    )

    config["output_file"] = os.getenv(
        "OUTPUT_FILE",
        config["output_file"]
    )

    config["log_file"] = os.getenv(
        "LOG_FILE",
        config["log_file"]
    )

    return config