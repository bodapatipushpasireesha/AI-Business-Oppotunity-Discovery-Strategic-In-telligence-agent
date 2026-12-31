
import os
import requests

from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv


# Load environment variables
load_dotenv()

NEWS_API_KEY = os.getenv("NEWS_API_KEY")


# ---------------------------------
# Industry Search Mapping
# ---------------------------------

INDUSTRY_QUERIES = {
    "healthcare": (
        '"healthcare technology" OR medicine OR '
        'hospital OR medical OR biotechnology OR '
        '"AI diagnosis"'
    ),

    "health": (
        'healthcare OR medical OR hospital OR '
        'biotechnology OR "digital health"'
    ),

    "ai": (
        '"artificial intelligence" OR '
        '"machine learning" OR "generative AI" OR '
        'robotics OR "large language model" OR '
        '"AI technology"'
    ),

    "artificial intelligence": (
        '"artificial intelligence" OR '
        '"machine learning" OR automation OR '
        '"generative AI"'
    ),

    "finance": (
        'finance OR fintech OR banking OR '
        'investment OR "financial technology"'
    ),

    "fintech": (
        'fintech OR "digital banking" OR '
        'payment OR lending OR "financial technology"'
    ),

    "education": (
        'education OR edtech OR "online learning" OR '
        '"education technology"'
    ),

    "security": (
        'cybersecurity OR "data security" OR '
        'privacy OR "information security" OR '
        '"threat detection"'
    ),
}


# ---------------------------------
# Industry Relevance Keywords
# ---------------------------------

INDUSTRY_KEYWORDS = {
    "healthcare": [
        "healthcare", "medicine", "hospital",
        "medical", "biotechnology", "diagnosis",
        "patient", "clinical"
    ],

    "health": [
        "health", "medical", "hospital",
        "healthcare", "biotechnology",
        "patient", "clinical"
    ],

    "ai": [
        "artificial intelligence",
        "machine learning",
        "generative ai",
        "robotics",
        "large language model",
        "ai technology",
        "neural network",
        "deep learning",
        "ai-powered",
        "chatbot"
    ],

    "artificial intelligence": [
        "artificial intelligence",
        "machine learning",
        "automation",
        "generative ai",
        "robotics",
        "neural network"
    ],

    "finance": [
        "finance", "fintech", "banking",
        "investment", "financial technology",
        "payments", "lending"
    ],

    "fintech": [
        "fintech", "digital banking",
        "payment", "lending",
        "financial technology", "banking"
    ],

    "education": [
        "education", "edtech",
        "online learning", "e-learning",
        "educational technology",
        "digital education"
    ],

    "security": [
        "cybersecurity", "data security",
        "privacy", "information security",
        "threat detection", "cyber attack",
        "network security"
    ],
}


# ---------------------------------
# Check Industry Relevance
# ---------------------------------

def is_relevant_article(article, industry):

    industry_key = industry.lower().strip()

    keywords = INDUSTRY_KEYWORDS.get(
        industry_key,
        [industry_key]
    )

    title = article.get("title") or ""
    description = article.get("description") or ""

    content = f"{title} {description}".lower()

    return any(
        keyword in content
        for keyword in keywords
    )


# ---------------------------------
# News API Tool
# ---------------------------------

def search_news(industry: str):

    if not NEWS_API_KEY:

        return {
            "error": "NEWS_API_KEY not found",
            "industry": industry,
            "articles": [],
            "count": 0
        }

    url = "https://newsapi.org/v2/everything"

    industry_key = industry.lower().strip()

    query = INDUSTRY_QUERIES.get(
        industry_key,
        f'"{industry}"'
    )

    # Fetch recent articles
    from_date = (
        datetime.now(timezone.utc)
        - timedelta(days=30)
    ).strftime("%Y-%m-%d")

    params = {
        "q": query,
        "apiKey": NEWS_API_KEY,
        "language": "en",
        "sortBy": "relevancy",
        "from": from_date,
        "pageSize": 50
    }

    try:

        print("\n========== NEWS API ==========")
        print("Industry:", industry)
        print("News API Query:", query)
        print("==============================\n")

        response = requests.get(
            url,
            params=params,
            timeout=15
        )

        response.raise_for_status()

        data = response.json()

        # API Error Handling
        if data.get("status") != "ok":

            print("News API Error:", data)

            return {
                "error": data.get(
                    "message",
                    "Unknown API error"
                ),
                "industry": industry,
                "articles": [],
                "count": 0
            }

        articles = []
        seen_urls = set()
        seen_titles = set()

        # ---------------------------------
        # Filter Relevant Articles
        # ---------------------------------

        for article in data.get("articles", []):

            if not is_relevant_article(
                article,
                industry
            ):
                continue

            title = article.get("title") or ""
            description = article.get("description") or ""
            article_url = article.get("url") or ""

            if not title or not article_url:
                continue

            normalized_title = title.lower().strip()

            # Remove duplicates
            if article_url in seen_urls:
                continue

            if normalized_title in seen_titles:
                continue

            seen_urls.add(article_url)
            seen_titles.add(normalized_title)

            articles.append({
                "title": title,
                "description": description,
                "url": article_url,
                "published_at": (
                    article.get("publishedAt") or ""
                )
            })

            # Limit displayed results to five
            if len(articles) >= 5:
                break

        print(
            "Total articles received:",
            len(data.get("articles", []))
        )

        print(
            "Relevant articles:",
            len(articles)
        )

        return {
            "industry": industry,
            "articles": articles,
            "count": len(articles)
        }

    except requests.exceptions.RequestException as error:

        print("News API Request Error:", str(error))

        return {
            "error": str(error),
            "industry": industry,
            "articles": [],
            "count": 0
        }

    except Exception as error:

        print("News API Error:", str(error))

        return {
            "error": str(error),
            "industry": industry,
            "articles": [],
            "count": 0
        }
