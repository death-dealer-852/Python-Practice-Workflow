from src.config import load_config


def test_load_config():

    config = load_config()

    assert config is not None

    assert (
        config["input_file"]
        ==
        "data/employees_valid.csv"
    )

    assert (
        config["output_file"]
        ==
        "data/employee_bonus.csv"
    )

    assert (
        config["log_file"]
        ==
        "logs/pipeline.log"
    )