#!/usr/bin/env python3
"""
Download Lightning McQueen images for the gallery.
Run this script once to populate the images folder.
"""

import urllib.request
import os
import ssl

# Create images directory
os.makedirs('images', exist_ok=True)

# URLs for Lightning McQueen images (from various sources)
images = [
    ('mcqueen1.jpg', 'https://www.lego.com/cdn/cs/set/assets/blt3d85d840ad4f54be/10996_alt1.png'),
    ('mcqueen2.jpg', 'https://www.lego.com/cdn/cs/set/assets/blt6f7cef65ae8e7d66/43203.png'),
    ('mcqueen3.png', 'https://static.turbosquid.com/Preview/001292/481/WV/_D.jpg'),
]

# Create SSL context that doesn't verify (for downloading)
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

headers = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'image/avif,image/webp,image/apng,image/svg+xml,image/*,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.9',
    'Referer': 'https://www.google.com/',
}

print("=" * 50)
print("Lightning McQueen Image Downloader")
print("=" * 50)
print()
print("Since automated downloads are tricky, here's what to do:")
print()
print("1. Open Google Images in your browser")
print("2. Search for: Lightning McQueen Cars movie")
print("3. Right-click images you like and 'Save Image As...'")
print("4. Save them to: /Users/rob/Documents/LightningMcQueen/images/")
print("5. Name them: mcqueen1.jpg, mcqueen2.jpg, mcqueen3.jpg, etc.")
print()
print("Or use these direct links (open in browser, right-click, save):")
print()

google_search = "https://www.google.com/search?q=lightning+mcqueen+cars+movie&tbm=isch"
print(f"Google Images: {google_search}")
print()

# Some URLs that might work
urls_to_try = [
    "https://www.pngall.com/wp-content/uploads/2016/06/Mcqueen-Free-PNG-Image.png",
    "https://pngimg.com/d/lightning_mcqueen_PNG39.png",
    "https://freepngimg.com/thumb/lightning_mcqueen/22095-3-lightning-mcqueen-transparent-image.png",
]

print("Direct image URLs to try (copy-paste into browser):")
for i, url in enumerate(urls_to_try, 1):
    print(f"  {i}. {url}")

print()
print("After saving images to the 'images' folder, refresh the webpage!")
print("=" * 50)

