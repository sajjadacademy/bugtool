import logging
import os
from colorama import init, Fore, Style

# Initialize colorama
init(autoreset=True)

class UnsafeLogger(logging.Logger):
    def __init__(self, name, level=logging.NOTSET):
        super().__init__(name, level)

def setup_logger(name, log_file, level=logging.INFO):
    """Function to setup as many loggers as you want"""
    
    formatter = logging.Formatter('%(asctime)s %(levelname)s %(message)s')
    
    handler = logging.FileHandler(log_file)        
    handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger = logging.getLogger(name)
    logger.setLevel(level)
    logger.addHandler(handler)
    logger.addHandler(console_handler)

    return logger

def log_info(message):
    print(f"{Fore.GREEN}[+] {message}{Style.RESET_ALL}")
    logging.info(message)

def log_warning(message):
    print(f"{Fore.YELLOW}[!] {message}{Style.RESET_ALL}")
    logging.warning(message)

def log_error(message):
    print(f"{Fore.RED}[-] {message}{Style.RESET_ALL}")
    logging.error(message)

def log_debug(message):
    print(f"{Fore.BLUE}[*] {message}{Style.RESET_ALL}")
    logging.debug(message)
