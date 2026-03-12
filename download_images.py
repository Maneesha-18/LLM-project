import os
import requests
from PIL import Image
from io import BytesIO

categories = [
    "blackheads", "combination_skin", "dark_circles", "dry_skin", 
    "normal_skin", "oily_skin", "open_pores", "whiteheads", "wrinkles"
]

def fetch_wiki_images():
    base_dir = "datasets"
    os.makedirs(base_dir, exist_ok=True)
    
    headers = {"User-Agent": "AI_Dataset_Bot/1.0 (https://example.org/)"}
    
    for category in categories:
        target_dir = os.path.join(base_dir, category)
        os.makedirs(target_dir, exist_ok=True)
        
        # Check existing
        existing = len([f for f in os.listdir(target_dir) if f.lower().endswith(('.png', '.jpg', '.jpeg'))])
        if existing >= 10:
            print(f"[{category}] Already has 10 images.")
            continue
            
        print(f"[{category}] Fetching from Wikimedia Commons...")
        
        # Search query
        query = category.replace('_', ' ') + " face"
        url = "https://commons.wikimedia.org/w/api.php"
        params = {
            "action": "query",
            "generator": "search",
            "gsrsearch": f"filetype:bitmap {query}",
            "gsrnamespace": "6", # File namespace
            "gsrlimit": "50",
            "prop": "imageinfo",
            "iiprop": "url|size",
            "format": "json"
        }
        
        res = requests.get(url, params=params, headers=headers).json()
        pages = res.get('query', {}).get('pages', {})
        
        if not pages:
            # Fallback query without 'face' if too strict
            params["gsrsearch"] = f"filetype:bitmap {category.replace('_', ' ')}"
            res = requests.get(url, params=params, headers=headers).json()
            pages = res.get('query', {}).get('pages', {})
        
        for page_id, page_data in pages.items():
            if existing >= 10:
                break
                
            imageinfo = page_data.get('imageinfo', [{}])[0]
            img_url = imageinfo.get('url')
            width = imageinfo.get('width', 0)
            
            if not img_url or width < 400: # allow slightly smaller
                continue
                
            try:
                img_res = requests.get(img_url, headers=headers, timeout=10)
                if img_res.status_code == 200:
                    img = Image.open(BytesIO(img_res.content))
                    if img.format not in ['JPEG', 'PNG']:
                        img = img.convert('RGB')
                        
                    ext = 'jpg' if img.format == 'JPEG' else 'png'
                    filename = f"{category}_{existing+1}.{ext}"
                    dest_path = os.path.join(target_dir, filename)
                    
                    # Ensure minimum 512 size
                    if img.width < 512 or img.height < 512:
                        img = img.resize((max(512, img.width), max(512, img.height)), Image.Resampling.LANCZOS)
                        
                    if ext == 'jpg':
                        img = img.convert('RGB')
                    img.save(dest_path, "JPEG" if ext == 'jpg' else "PNG")
                    print(f"  -> Saved {filename}")
                    existing += 1
            except Exception as e:
                pass

if __name__ == "__main__":
    fetch_wiki_images()
