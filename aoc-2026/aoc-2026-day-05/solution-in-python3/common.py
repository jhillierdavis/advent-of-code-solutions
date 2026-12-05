# Shared helper libraries
from helpers import fileutils

# Logging libraries
import logging
import logging.config

# create logger
logging.config.fileConfig('logging.conf')
logger = logging.getLogger(__name__)
logger = logging.getLogger('simpleLogger')


def process_button_press(input, button):
    value = input
    operation = button[1:-1]
    #logger.debug(f"Processing operation: {operation}")
    if operation.isdigit():
        if input == 0:
            value = int(operation)
        else:
            value = value * 10 + int(operation)
    elif operation[0] == '*':
        factor = int(operation[1:])
        value = value * factor
    elif operation[0] == '/':
        divisor = int(operation[1:])
        if divisor != 0:
            value = value // divisor
        else:
            logger.warning("Division by zero attempted")
    elif '->' in operation:
        parts = operation.split('->')
        if len(parts) == 2 and parts[0].isdigit() and parts[1].isdigit():
            old, new = parts
            value = int(str(value).replace(old, new))
    elif operation == 'oct':
        value = int(oct(value)[2:]) 
    elif operation == 'bksp':
        if value < 10:
            value = 0
        else:
            value = int(str(value)[:-1]) if value != 0 else 0
    else:
        logger.warning(f"Unknown operation: {operation}")
    return value


def process_button_press_sequence(button_press_sequence):
    value = 0

    for button_press in button_press_sequence.split():
        value = process_button_press(value, button_press)
    return value