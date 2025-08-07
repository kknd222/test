import os
import shutil
import time
import config

def log_error(message):
    """Logs an error message to the error log file specified in config."""
    try:
        # Ensure the directory for the log file exists
        os.makedirs(os.path.dirname(config.ERROR_LOG_PATH), exist_ok=True)
        with open(config.ERROR_LOG_PATH, 'a', encoding='utf-8') as error_log:
            timestamp = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
            error_log.write(f"{timestamp} - {message}\n")
    except Exception as e:
        # If logging to file fails, print to console as a fallback.
        print(f"CRITICAL: Failed to write to log file at {config.ERROR_LOG_PATH}. Error: {e}")
        print(f"Original error message: {message}")

def remove_directory(dir_path):
    """Removes a directory and all its contents."""
    if not os.path.isdir(dir_path):
        print(f"Directory not found, skipping removal: {dir_path}")
        return
    try:
        shutil.rmtree(dir_path)
        print(f"Successfully removed directory: {dir_path}")
    except Exception as e:
        error_message = f"Failed to remove directory {dir_path}: {e}"
        log_error(error_message)
        print(error_message)

def setup_directories():
    """Creates the necessary directories for the application to run."""
    paths_to_create = [
        config.DOCUMENT_PATH,
        config.IMAGE_DOCUMENT_PATH,
        config.PDF_DOCUMENT_PATH
    ]
    print("Setting up directories...")
    for path in paths_to_create:
        try:
            os.makedirs(path, exist_ok=True)
            print(f"Directory ensured: {path}")
        except Exception as e:
            # This is a critical failure. Log it and exit.
            error_message = f"Fatal: Could not create required directory {path}: {e}"
            log_error(error_message)
            print(error_message)
            # Exit because the application cannot proceed without these directories.
            exit(1)
