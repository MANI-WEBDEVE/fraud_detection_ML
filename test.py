from src.fraud_detection.logger import logging
from src.fraud_detection.exceptions import CustomException
import sys

if __name__=="__main__":
    logging.info("Logging has started!")

    try:
        a = 1 / 0  # Yeh error generate karega
    except Exception as e:
        logging.info("Divide by zero error")
        raise CustomException(e, sys)