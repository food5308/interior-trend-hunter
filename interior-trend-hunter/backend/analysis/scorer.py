from kiwipiepy import Kiwi
from collections import Counter
import re

# Major brands to exclude (Novelty check)
MAJOR_BRANDS = ['한샘', '리바트', '이케아', 'IKEA', '일룸', '까사미아', '시먼스', '에이스침대', '오늘의집']

# Ads keywords
AD_KEYWORDS = ['광고', '협찬', '소정의 원고료', '제작비 지원', '파트너스 활동', '쿠팡 파트너스']

kiwi = Kiwi()

def extract_candidates(text_list):
    """
    Extracts potential brand names (NNP: Proper Noun, NNG: General Noun) from a list of text.
    Returns a Counter of brand candidates.
    """
    all_nouns = []
    for text in text_list:
        if filter_ads(text):
            continue
            
        # Analyze
        try:
            tokens = kiwi.tokenize(text)
            # Filter nouns: NNG, NNP, ENG (SL)
            valid_tokens = [
                t.form for t in tokens 
                if t.tag in ['NNG', 'NNP', 'SL'] 
                and len(t.form) > 1 
                and t.form not in AD_KEYWORDS 
                and t.form not in MAJOR_BRANDS
            ]
            all_nouns.extend(valid_tokens)
        except Exception:
            continue
        
    return Counter(all_nouns)

def analyze_sentiment(text):
    # Simple dictionary-based for Korean
    pos_keywords = ['예뻐요', '좋아요', '추천', '강추', '만족', '깔끔', '감성', '최고', '굿']
    neg_keywords = ['별로', '실망', '반품', '불편', '최악', '비추', '나쁨']
    
    score = 0
    for word in pos_keywords:
        if word in text:
            score += 1
    for word in neg_keywords:
        if word in text:
            score -= 1
            
    return score

def filter_ads(text):
    for keyword in AD_KEYWORDS:
        if keyword in text:
            return True
    return False

def is_major_brand(brand_name):
    return any(major in brand_name for major in MAJOR_BRANDS)

def calculate_rising_score(brand_name, mentions, sentiment_score, growth_rate):
    novelty_score = 10 if not is_major_brand(brand_name) else 0
    growth_score = min(growth_rate * 100, 50) # Cap at 50
    sentiment_score = sentiment_score * 2
    
    total_score = novelty_score + growth_score + sentiment_score
    return round(total_score, 2)
