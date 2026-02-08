from playwright.sync_api import sync_playwright
import time

def scrape_youtube_comments(keywords=['인테리어', '룸투어', '랜선집들이']):
    data = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
            locale='ko-KR'
        )
        page = context.new_page()
        
        for keyword in keywords:
            print(f"Searching YouTube for {keyword}...")
            try:
                page.goto(f"https://www.youtube.com/results?search_query={keyword}", timeout=10000)
                time.sleep(3)
                
                # Get video links - use more robust selector
                # identifying video format
                video_elements = page.locator('ytd-video-renderer').all()
                
                video_links = []
                for v in video_elements[:3]: # Top 3 only to save time
                    try:
                        link_el = v.locator('a#thumbnail')
                        url = link_el.get_attribute("href")
                        if url and 'watch' in url:
                            video_links.append(f"https://www.youtube.com{url}")
                    except:
                        continue
                
                for link in video_links:
                    try:
                        print(f"Scraping video: {link}")
                        page.goto(link, timeout=10000)
                        time.sleep(3)
                        
                        # Scroll to comments (YouTube needs scroll to trigger comments load)
                        page.mouse.wheel(0, 600)
                        time.sleep(1)
                        page.mouse.wheel(0, 2000) # Scroll deeper
                        time.sleep(3)
                        
                        # Extract comments
                        # YouTube comment selector often changes. 
                        # Try generic text extraction from comment section
                        
                        comments = page.locator('#content-text').all()
                        
                        if not comments:
                            # Try verifying if comments are disabled or selector changed
                            print("No comments found (selector might be wrong or comments disabled).")
                        
                        for comment in comments[:10]: # Top 10 comments
                            text = comment.inner_text()
                            if len(text) > 5:
                                data.append({
                                    'source': 'YouTube',
                                    'keyword': keyword,
                                    'raw_text': text,
                                    'url': link,
                                    'timestamp': time.strftime("%Y-%m-%d")
                                })
                    except Exception as e:
                        print(f"Error scraping {link}: {e}")
                        continue
            except Exception as e:
                print(f"YouTube scraper error: {e}")
                
        browser.close()
    return data
