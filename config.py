import os
import socket

# --- Scraping Settings ---
FIRST_YEAR = 2018
LAST_YEAR = 2018

# --- Network Settings ---
SOCKET_TIMEOUT = 3
socket.setdefaulttimeout(SOCKET_TIMEOUT)
BASE_URL = 'http://www.nongji360.com'
YEAR_PAGE_URL_TEMPLATE = BASE_URL + '/e-book/?sy={year}'
VOLUME_PAGE_URL_TEMPLATE = BASE_URL + '/e-book/view.asp?{volume}'
MAX_RETRIES = 6

# --- File System Paths ---
# Using os.path.join for cross-platform compatibility
CURRENT_PATH = os.getcwd()
DOCUMENT_PATH = os.path.join(CURRENT_PATH, 'temp')
SUBLIST_PATH = os.path.join(DOCUMENT_PATH, 'List.txt')
ERROR_LOG_PATH = os.path.join(DOCUMENT_PATH, 'Error.txt')
IMAGE_DOCUMENT_PATH = os.path.join(DOCUMENT_PATH, 'image')
PDF_DOCUMENT_PATH = os.path.join(DOCUMENT_PATH, 'pdf')
