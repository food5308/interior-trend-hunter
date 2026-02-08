import json
import os
import pandas as pd
from datetime import datetime

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), 'data')
BRANDS_FILE = os.path.join(DATA_DIR, 'brands.json')

def load_brands():
    if not os.path.exists(BRANDS_FILE):
        return []
    try:
        with open(BRANDS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading brands: {e}")
        return []

def save_brands(brands_data):
    """
    Saves a list of brand dictionaries to JSON.
    Merges with existing data to update trends/scores if brand exists.
    """
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
        
    existing = {b['name']: b for b in load_brands()}
    
    for new_brand in brands_data:
        name = new_brand['name']
        if name in existing:
            # Update existing brand logic (e.g., append new mentions, update score)
            existing[name].update(new_brand) # Simple overwrite for now, can be smarter
            existing[name]['updated_at'] = datetime.now().isoformat()
        else:
            new_brand['first_discovered'] = datetime.now().isoformat()
            new_brand['updated_at'] = datetime.now().isoformat()
            existing[name] = new_brand
            
    with open(BRANDS_FILE, 'w', encoding='utf-8') as f:
        json.dump(list(existing.values()), f, ensure_ascii=False, indent=2)
    print(f"Saved {len(brands_data)} brands to {BRANDS_FILE}")

def export_to_csv():
    brands = load_brands()
    if not brands:
        return
    df = pd.DataFrame(brands)
    csv_path = os.path.join(DATA_DIR, 'brands_export.csv')
    df.to_csv(csv_path, index=False, encoding='utf-8-sig')
    print(f"Exported to {csv_path}")
