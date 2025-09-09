# Ubuntu_Requests
# Image Fetcher (Ubuntu Principles Edition)

This Python script allows you to download images from the web and save them into a local folder called **Fetched_Images**.  
It is designed with the Ubuntu philosophy in mind:  
- **Community**: Connects with the wider web by fetching images.  
- **Respect**: Handles errors gracefully without crashing.  
- **Sharing**: Organizes fetched images into one folder for easy sharing.  
- **Practicality**: Provides a simple, useful tool for saving images.  

---

## Features
- Prompts you to enter a URL containing an image.  
- Creates a `Fetched_Images` folder automatically (if it doesn’t exist).  
- Downloads the image and saves it with a proper filename.  
- If the URL does not provide a filename, a unique one is generated.  
- Handles errors (e.g., invalid URLs, timeouts, connection issues) gracefully.  

---

## Requirements
- Python 3.6 or higher  
- [requests](https://pypi.org/project/requests/) library  

Install the dependency with:
```bash
pip install requests

  ## Usage

1. Clone or download this repository.

2. Run the script:
  python fetch_image.py
3. Enter an image URL when prompted.

4. The image will be saved in the Fetched_Images folder.
   
   ##Example
Enter the image URL: https://example.com/photo.jpg
✅ Image successfully saved to Fetched_Images/photo.jpg

If no filename can be extracted:
   Enter the image URL: https://example.com/view?id=123
   ✅ Image successfully saved to Fetched_Images/image_abcd1234efgh.jpg

 ## Error Handling

Invalid URL → Suggests adding http:// or https://.

HTTP errors (404, 403, etc.) → Prints the error code.

Connection errors → Suggests checking internet connection.

Timeouts → Prints a timeout warning.

  ##License

This project is open for sharing and learning.
Feel free to use, improve, and share with others (Ubuntu spirit 🌍).

---

👉 Do you want me to also **package it with a `requirements.txt`** so it’s easy to set up in one command?
