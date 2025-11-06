import requests
import os
from urllib.parse import urlparse

def fetch_image(url):
    """
    Function to fetch and save a single image from a given URL.
    Includes:
    - Directory creation
    - File duplication check
    - Image validation
    - Logging successful downloads
    """
    try:
        # Create directory if it doesn’t exist
        os.makedirs("Fetched_Images", exist_ok=True)

        # Fetch image data
        response = requests.get(url.strip(), timeout=10)
        response.raise_for_status()  # Raise an error for bad HTTP responses

        # Check if the content is an actual image
        if "image" not in response.headers.get("Content-Type", ""):
            print(f"The content from {url} is not an image. Skipping...")
            return

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # Generate default filename if missing
        if not filename:
            filename = "downloaded_image.jpg"

        filepath = os.path.join("Fetched_Images", filename)

        # Check for duplicates
        if os.path.exists(filepath):
            print(f" Skipping duplicate: {filename}")
            return

        # Save the image in binary mode
        with open(filepath, "wb") as file:
            file.write(response.content)

        # Log the successful download
        with open("Fetched_Images/download_log.txt", "a") as log:
            log.write(f"{filename} fetched from {url}\n")

        print(f"Successfully fetched: {filename}")
        print(f"   → Saved to {filepath}\n")

    # Graceful error handling
    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error for {url}: {e}")
    except Exception as e:
        print(f"✗ An unexpected error occurred for {url}: {e}")

def main():
    print("🌍 Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Ask user for one or more URLs
    urls = input("Please enter image URLs (separate multiple URLs with commas):\n> ").split(",")

    print("\nConnecting to the community...\n")

    # Fetch each image in the list
    for url in urls:
        if url.strip():  # Avoid empty inputs
            fetch_image(url)

    print("\nConnection strengthened. Community enriched. 🙌")
    print("Check the 'Fetched_Images' folder for your downloaded images.")

if __name__ == "__main__":
    main()
