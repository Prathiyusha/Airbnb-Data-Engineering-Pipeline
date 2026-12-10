
import yaml
import mysql.connector

from pathlib import Path


def get_db_connection():
    config_path = Path("config/config.yaml")

    with open(config_path, "r") as file:
        config = yaml.safe_load(file)

    db_config = config["database"]

    connection = mysql.connector.connect(
        host=db_config["host"],
        port=db_config["port"],
        user=db_config["user"],
        password=db_config["password"],
        database=db_config["database"]
    )

    return connection
