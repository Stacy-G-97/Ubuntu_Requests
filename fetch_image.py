import os
import requests
from urllib.parse import urlparse

def fetch_image():
    print("🌍 Ubuntu Image Collector")
    print("A simple way to gather and organize images from the web\n")

    url = input("Enter an image URL (or type 'exit' to quit): ").strip()
    if url.lower() == "exit":
        print("👋 Goodbye. Stay connected, stay sharing.")
        return

    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    try:
        # Fetch image from the web
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        # Work out a filename
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # Create a numbered name if one isn't provided
        if not filename or "." not in filename:
            existing_files = os.listdir(save_dir)
            count = sum(1 for f in existing_files if f.startswith("image_"))
            filename = f"image_{count + 1}.jpg"

        filepath = os.path.join(save_dir, filename)

        # Save the image locally
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✅ Image fetched: {filename}")
        print(f"📂 Saved in: {filepath}")
        print("✨ Another connection made. Knowledge shared.\n")

    except requests.exceptions.MissingSchema:
        print("⚠️ That doesn’t look like a valid link. Please include http:// or https://")
    except requests.exceptions.HTTPError as e:
        print(f"⚠️ Server returned an error: {e}")
    except requests.exceptions.ConnectionError:
        print("⚠️ Could not connect. Please check your internet.")
    except requests.exceptions.Timeout:
        print("⚠️ The request took too long and was stopped.")
    except Exception as e:
        print(f"⚠️ Something unexpected happened: {e}")

if __name__ == "__main__":
    fetch_image()
