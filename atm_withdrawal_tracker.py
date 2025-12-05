import logging
import sys

#Creating my logger
atm_logger = logging.getLogger(__name__)
atm_logger.setLevel(logging.INFO)

#Creating the handler
atm_handler = logging.FileHandler("atm.log")

#Creating a Formatter
formatter = logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

#Add a formatter to handler
atm_handler.setFormatter(formatter)

#Add the handler to the logger
atm_logger.addHandler(atm_handler)


total_balance = 500

try:
    withdrawal_amount = int(input("Please enter an amount: "))
    atm_logger.info(f"The entered amount was {withdrawal_amount}")
    if withdrawal_amount > total_balance:
        atm_logger.error(f"The entered amount is greater then the current account balance. ")
        
    else:
        total_balance = total_balance - withdrawal_amount
        atm_logger.info(f"The remaining balance is {total_balance}")

        if total_balance < 100:
            atm_logger.warning(f"The current account balance has reached less then 100.")
except ValueError:
    atm_logger.error(f"Invalid Input: The entered amount must be a number: ")

