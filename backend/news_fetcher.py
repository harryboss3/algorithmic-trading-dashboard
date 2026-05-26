import feedparser
from bs4 import BeautifulSoup
from datetime import datetime, timedelta, timezone
import time

# We specifically target Finance and Market feeds to ensure relevance
FEEDS = [
    "https://search.cnbc.com/rs/search/combinedcms/view.xml?partnerId=wrss01&id=10000664", # CNBC Finance/Markets
    "https://www.coindesk.com/arc/outboundfeeds/rss/", # CoinDesk Crypto
    "https://search.cnbc.com/rs/search/combinedcms/view.xml?partnerId=wrss01&id=15839069", #CNBC Investing
    "https://search.cnbc.com/rs/search/combinedcms/view.xml?partnerId=wrss01&id=100646281", #CNBC Financial Advice
    "https://search.cnbc.com/rs/search/combinedcms/view.xml?partnerId=wrss01&id=21324812", #CNBC Personal Finance
    "https://search.cnbc.com/rs/search/combinedcms/view.xml?partnerId=wrss01&id=19854910", #CNBC Tech
]

def clean_html(raw_html):
    if not raw_html:
        return ""
    soup = BeautifulSoup(raw_html, "html.parser")
    return soup.get_text(separator=" ").strip()

def fetch_latest_news(limit_per_feed=10):
    """
    Fetches the latest news articles from finance/market RSS feeds from the past 30 days.
    Returns a list of dicts: [{'source': '...', 'title': '...', 'summary': '...', 'link': '...'}]
    """
    articles = []
    thirty_days_ago = datetime.now(timezone.utc) - timedelta(days=30)

    for feed_url in FEEDS:
        parsed = feedparser.parse(feed_url)
        source_name = parsed.feed.get('title', 'Finance News')
        
        # Simplify common feed names
        if 'CNBC' in source_name:
            source_name = 'CNBC'
        elif 'CoinDesk' in source_name:
            source_name = 'CoinDesk'
            
        added = 0
        for entry in parsed.entries:
            if limit_per_feed is not None and added >= limit_per_feed:
                break
                
            # Filter by 30 days
            published_parsed = entry.get('published_parsed')
            if published_parsed:
                pub_date = datetime.fromtimestamp(time.mktime(published_parsed), timezone.utc)
                if pub_date < thirty_days_ago:
                    continue
                    
            title = entry.get('title', '')
            summary = entry.get('summary', '') or entry.get('description', '')
            link = entry.get('link', '')
            
            # Clean any HTML from the summary (often found in RSS descriptions)
            clean_summary = clean_html(summary)
            
            # If summary is too long, truncate it so the LLM prompt doesn't explode
            if len(clean_summary) > 400:
                clean_summary = clean_summary[:397] + "..."
                
            articles.append({
                "source": source_name,
                "title": title,
                "summary": clean_summary,
                "link": link
            })
            added += 1
            
    return articles

if __name__ == "__main__":
    # Test script execution
    news = fetch_latest_news()
    for n in news:
        print(f"[{n['source']}] {n['title']}\n  {n['summary'][:100]}...\n")
