import sys
import os

# Add backend to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from backend.scrapers.ohou import scrape_ohou_trends
from backend.scrapers.youtube import scrape_youtube_comments
from backend.scrapers.naver import scrape_naver_blogs
from backend.analysis.scorer import extract_candidates, calculate_rising_score, analyze_sentiment
from backend.storage.local_db import save_brands, load_brands

def main():
    print(">>> Starting Interior Trend Hunter...")
    
    # 1. Collect Data
    print("[1/4] Scraping Ohou...")
    ohou_data = scrape_ohou_trends()
    
    print("[2/4] Scraping YouTube...")
    youtube_data = scrape_youtube_comments()
    
    print("[3/4] Scraping Naver...")
    naver_data = scrape_naver_blogs()
    
    all_data = ohou_data + youtube_data + naver_data
    print(f"Collected {len(all_data)} items total.")
    
    # 2. Extract Brands (Candidates)
    print("[4/4] Analyzing & Scoring...")
    all_texts = [d['raw_text'] for d in all_data]
    candidates = extract_candidates(all_texts)
    
    # Load existing to compare growth
    existing_brands = {b['name']: b for b in load_brands()}
    
    final_brands = []
    
    for name, count in candidates.most_common(50): # Top 50 candidates
        # Basic Sentiment Analysis on texts containing the brand
        related_texts = [t for t in all_texts if name in t]
        sentiment_sum = sum(analyze_sentiment(t) for t in related_texts)
        avg_sentiment = sentiment_sum / len(related_texts) if related_texts else 0
        
        # Growth Calculation
        prev_data = existing_brands.get(name, {})
        prev_mentions = prev_data.get('mentions', 0)
        growth_rate = (count - prev_mentions) / prev_mentions if prev_mentions > 0 else 1.0 # 100% growth if new
        
        # Calculate Score
        score = calculate_rising_score(name, count, avg_sentiment, growth_rate)
        
        brand_entry = {
            'name': name,
            'mentions': count,
            'sentiment_score': round(avg_sentiment, 2),
            'growth_rate': round(growth_rate, 2),
            'rising_score': score,
            'related_keywords': [], # Placeholder for now
            'sources': list(set([d['source'] for d in all_data if name in d['raw_text']]))
        }
        final_brands.append(brand_entry)
        
    # 3. Save
    final_brands.sort(key=lambda x: x['rising_score'], reverse=True)
    save_brands(final_brands)
    print(">>> Done! Data saved.")

if __name__ == "__main__":
    main()
