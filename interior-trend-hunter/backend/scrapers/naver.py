from playwright.sync_api import sync_playwright
import time
import urllib.parse

def scrape_naver_blogs(keywords=['신상 가구', '인테리어 브랜드 추천']):
    data = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        )
        page = context.new_page()
        
        for keyword in keywords:
            query = urllib.parse.quote(keyword)
            # Naver Blog Search URL (sorted by date)
            url = f"https://search.naver.com/search.naver?where=blog&query={query}&sm=tab_opt&nso=so:dd,p:1w" # 1 week
            
            print(f"Scraping Naver for {keyword}...")
            try:
                page.goto(url, timeout=10000)
                time.sleep(3)
                
                # Naver Search Results are usually in a list
                # Look for 'view_wrap' or generic structure
                
                # Select title links
                links = page.locator('.title_link').all()
                descriptions = page.locator('.dsc_link').all()
                
                count = min(len(links), len(descriptions), 10)
                
                for i in range(count):
                    try:
                        title = links[i].inner_text()
                        link = links[i].get_attribute('href')
                        desc = descriptions[i].inner_text()
                        
                        full_text = f"{title} {desc}"
                        
                        data.append({
                            'source': 'Naver',
                            'keyword': keyword,
                            'raw_text': full_text,
                            'url': link,
                            'timestamp': time.strftime("%Y-%m-%d")
                        })
                    except Exception as e:
                        continue
            except Exception as e:
                print(f"Naver scraper error: {e}")
                
        browser.close()
    return data
