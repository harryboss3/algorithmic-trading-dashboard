import requests
import json
import re

OLLAMA_API_URL = "http://localhost:11434/api/generate"

def assess_article_with_llm(model_name, article):
    prompt = f"""You are a quantitative financial analyst. Assess the impact of the following news article on the portfolio targets: GOLD, CRYPTO, or TECH STOCKS.

Article Source: {article['source']}
Article Title: {article['title']}
Article Summary: {article['summary']}

Task:
Determine which target (GOLD, CRYPTO, or TECH STOCKS) is most impacted by this news.
Determine the verdict: STRONG +, MODERATE +, LOW +, STRONG -, MODERATE -, or LOW -.
Determine the impact: positive, negative, or neutral.
Write a 1-sentence summary of your reasoning.

You MUST respond in strict JSON format. DO NOT output any markdown, backticks, or explanation. ONLY output the raw JSON object.
Format:
{{
  "target": "ONE OF: GOLD, CRYPTO, TECH STOCKS",
  "verdict": "ONE OF: STRONG +, MODERATE +, LOW +, STRONG -, MODERATE -, LOW -",
  "impact": "ONE OF: positive, negative, neutral",
  "summary": "1-sentence reasoning"
}}
"""

    payload = {
        "model": model_name,
        "prompt": prompt,
        "stream": False,
        "format": "json"  # Instruct Ollama to return JSON if supported by the model
    }
    
    try:
        print(f"Sending to Ollama [{model_name}]: {article['title']}")
        response = requests.post(OLLAMA_API_URL, json=payload, timeout=120)
        response.raise_for_status()
        result = response.json()
        response_text = result.get('response', '')
        
        # Robust JSON extraction fallback
        # Even with format="json", smaller models sometimes wrap output in ```json ... ```
        json_match = re.search(r'\{.*\}', response_text, re.DOTALL)
        if json_match:
            data = json.loads(json_match.group(0))
        else:
            data = json.loads(response_text)
            
        # Merge LLM insight with original article metadata
        return {
            "source": article["source"],
            "title": article["title"],
            "summary": data.get("summary", article["summary"]),
            "link": article["link"],
            "target": data.get("target", "UNKNOWN").upper(),
            "verdict": data.get("verdict", "NEUTRAL 0"),
            "impact": data.get("impact", "neutral").lower()
        }
        
    except Exception as e:
        print(f"Error calling Ollama for article '{article['title']}': {e}")
        # Return a safe fallback so the UI doesn't crash on one bad article
        return {
            "source": article["source"],
            "title": article["title"],
            "summary": f"(LLM Error) Original: {article['summary']}",
            "link": article["link"],
            "target": "UNKNOWN",
            "verdict": "NEUTRAL 0",
            "impact": "neutral"
        }

def assess_articles_batch(model_name, articles_batch):
    articles_text = ""
    for i, article in enumerate(articles_batch):
        articles_text += f"[{i}]\nSource: {article['source']}\nTitle: {article['title']}\nSummary: {article['summary']}\n\n"

    prompt = f"""You are a quantitative financial analyst. Assess the impact of the following news articles on the following specific assets (symbol universe):
Gold: XAU
Crypto: BTC, ETH, BNB
Tech Stocks: TSLA, MSFT, NVDA, GOOGL, AAPL, AMZN
Index: S&P500

Articles:
{articles_text}
Task:
For each article, determine which SPECIFIC SYMBOL (e.g. XAU, BTC, AAPL, S&P500) from the universe is most impacted.
Determine the verdict: STRONG +, MODERATE +, LOW +, STRONG -, MODERATE -, or LOW -.
Determine the impact: positive, negative, or neutral.
Write a 1-sentence summary of your reasoning.

You MUST respond in strict JSON format as a list of objects. DO NOT output any markdown, backticks, or explanation. ONLY output the raw JSON array.
Format:
[
  {{
    "index": 0,
    "target": "ONE OF THE SYMBOLS (e.g. BTC, NVDA, XAU, S&P500)",
    "verdict": "ONE OF: STRONG +, MODERATE +, LOW +, STRONG -, MODERATE -, LOW -",
    "impact": "ONE OF: positive, negative, neutral",
    "summary": "1-sentence reasoning"
  }}
]
"""

    payload = {
        "model": model_name,
        "prompt": prompt,
        "stream": False,
    }
    
    results = []
    
    try:
        print(f"Sending batch of {len(articles_batch)} articles to Ollama [{model_name}]...")
        response = requests.post(OLLAMA_API_URL, json=payload, timeout=300)
        response.raise_for_status()
        result = response.json()
        response_text = result.get('response', '')
        
        # Robust JSON extraction fallback
        json_match = re.search(r'\[.*\]', response_text, re.DOTALL)
        if json_match:
            data_list = json.loads(json_match.group(0))
        else:
            data_list = json.loads(response_text)
            
        # Ensure we don't index out of bounds if LLM returns fewer items
        for i, article in enumerate(articles_batch):
            if i < len(data_list):
                data = data_list[i]
                results.append({
                    "source": article["source"],
                    "title": article["title"],
                    "summary": data.get("summary", article["summary"]),
                    "link": article["link"],
                    "target": data.get("target", "UNKNOWN").upper(),
                    "verdict": data.get("verdict", "NEUTRAL 0"),
                    "impact": data.get("impact", "neutral").lower()
                })
            else:
                results.append({
                    "source": article["source"],
                    "title": article["title"],
                    "summary": f"(LLM Missed) Original: {article['summary']}",
                    "link": article["link"],
                    "target": "UNKNOWN",
                    "verdict": "NEUTRAL 0",
                    "impact": "neutral"
                })
                
        return results
        
    except Exception as e:
        print(f"Error calling Ollama for batch: {e}")
        # Return a safe fallback for all articles in batch
        for article in articles_batch:
            results.append({
                "source": article["source"],
                "title": article["title"],
                "summary": f"(LLM Error) Original: {article['summary']}",
                "link": article["link"],
                "target": "UNKNOWN",
                "verdict": "NEUTRAL 0",
                "impact": "neutral"
            })
        return results
