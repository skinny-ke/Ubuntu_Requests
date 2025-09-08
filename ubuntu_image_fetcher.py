import os
import requests
from urllib.parse import urlparse, unquote
import sys

def get_filename_from_url(url):
    # Extract the filename from URL path
    path = urlparse(url).path
    filename = os.path.basename(path)
    filename = unquote(filename)  # Decode URL encoding
    
    # If filename is empty or no extension, generate a default name
    if not filename or '.' not in filename:
        filename = "downloaded_image.jpg"
    return filename

def fetch_image(url, save_dir="Fetched_Images"):
    try:
        # Create directory if it doesn't exist
        os.makedirs(save_dir, exist_ok=True)
        
        print(f"Fetching image from: {url}")
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raises HTTPError for bad responses
        
        filename = get_filename_from_url(url)
        save_path = os.path.join(save_dir, filename)

        # Write the image in binary mode
        with open(save_path, 'wb') as f:
            f.write(response.content)

        print(f"Image saved successfully at: {save_path}")
    
    except requests.exceptions.RequestException as e:
        print(f"Failed to fetch the image. Error: {e}")
    except OSError as e:
        print(f"Failed to save the image. OS error: {e}")

def main():
    print("🌍 Ubuntu-Inspired Image Fetcher: 'I am because we are'")
    url = input("Please enter the image URL to fetch: ").strip()
    
    if not url:
        print("No URL provided. Exiting.")
        sys.exit(1)
    
    fetch_image(url)

if __name__ == "__main__":
    main()
