
import logging


def get_logger(name):

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler("automation.log", encoding="utf-8"),
            logging.StreamHandler()
        ]
    )

    return logging.getLogger(name)
