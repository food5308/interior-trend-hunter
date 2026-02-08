from playwright.sync_api import sync_playwright
import time
import random

def scrape_ohou_trends():
    data = []
    with sync_playwright() as p:
        # Launch headless browser
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        )
        page = context.new_page()
        
        # Go to Ohou Housewarming (popular)
        url = "https://ohou.se/projects?ordering=popular" 
        print(f"Scraping {url}...")
        try:
            page.goto(url, timeout=30000)
            time.sleep(5)
            
            # Scroll down to load more items
            for _ in range(3):
                page.mouse.wheel(0, 3000)
                time.sleep(2)
            
            # Ohou structure can be tricky. Look for generic 'article' or common classes.
            # Updated selector strategy: Look for any link with 'projects' in href that contains an image
            
            project_links = page.locator('a[href^="/projects/"]').all()
            
            unique_links = set()
            for link in project_links:
                href = link.get_attribute('href')
                if href and '/projects/' in href and len(href) > 15: # Filter out short links
                    unique_links.add(f"https://ohou.se{href}")
            
            print(f"Found {len(unique_links)} potential projects.")
            
            for link in list(unique_links)[:10]: # Limit to top 10
                try:
                    # We don't need to visit every page if we can get title from the list, 
                    # but visiting gives better text for analysis.
                    # For speed, let's just get the text visible on the list page if possible,
                    # OR visit quickly.
                    
                    # Let's visit for better data
                    print(f"Scraping project: {link}")
                    page.goto(link, timeout=10000)
                    time.sleep(2)
                    
                    # Extract title and content
                    title = page.title()
                    
                    # Get some main text (generic p tags)
                    paragraphs = page.locator('p').all_inner_texts()
                    content = " ".join(paragraphs[:5]) # First 5 paragraphs
                    
                    full_text = f"{title} {content}"
                    
                    item = {
                        'source': 'Ohou',
                        'raw_text': full_text,
                        'url': link,
                        'timestamp': time.strftime("%Y-%m-%d")
                    }
                    data.append(item)
                    
                    # Go back or just load next url directly
                except Exception as e:
                    print(f"Error scraping {link}: {e}")
                    continue
                    
        except Exception as e:
            print(f"Ohou scraper error: {e}")
            
        browser.close()
        
    return data

if __name__ == "__main__":
    result = scrape_ohou_trends()
    print(result)
