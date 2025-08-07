import urllib.request
import time
import config

def fetch_page_content(url, max_retries=config.MAX_RETRIES):
    """
    Fetches the content of a web page with a retry mechanism.
    Returns the page content as bytes, or None if it fails.
    """
    for attempt in range(max_retries):
        try:
            # The original code had increasing sleep time.
            time.sleep(attempt)
            req = urllib.request.Request(url)
            with urllib.request.urlopen(req) as response:
                content = response.read()
                return content
        except Exception as e:
            print(f"Attempt {attempt + 1} to fetch {url} failed: {e}")
    print(f"All {max_retries} attempts failed for {url}")
    return None

def download_image(url, save_path, max_retries=config.MAX_RETRIES):
    """
    Downloads an image from a URL and saves it to a specified path with a retry mechanism.
    Returns True on success, False on failure.
    """
    for attempt in range(max_retries):
        try:
            time.sleep(attempt)
            req = urllib.request.Request(url)
            with urllib.request.urlopen(req) as response:
                with open(save_path, 'wb') as out_file:
                    out_file.write(response.read())
                return True
        except Exception as e:
            print(f"Attempt {attempt + 1} to download {url} failed: {e}")
    print(f"All {max_retries} attempts failed for downloading {url}")
    return False
