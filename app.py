import feedparser
import requests
from bs4 import BeautifulSoup
from flask import Flask, jsonify, render_template
from src.preprocess import preprocess
from src.summarizer import summarize

app = Flask(__name__)


def clean_article(text: str) -> str:
    if text is None:
        return "No article content available"
    cleaned = text.replace("\n", " ").replace("...", " ").strip()
    return cleaned


def fetch_article_text_from_url(url: str) -> str:
    try:
        r = requests.get(url, timeout=8, headers={"User-Agent": "Mozilla/5.0"})
        r.raise_for_status()
        soup = BeautifulSoup(r.text, "html.parser")
        paragraphs = [p.get_text(strip=True) for p in soup.find_all("p") if p.get_text(strip=True)]
        body = " ".join(paragraphs)
        return body[:3000] if body else ""
    except Exception:
        return ""


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/news")
def news():
    rss_url = "https://finance.yahoo.com/rss/topstories"
    feed = feedparser.parse(rss_url)

    if not feed.entries:
        fallback = (
            "Stocks rallied today after stronger-than-expected earnings reports from major banks. "
            "Investors remain cautious about inflation and interest rates, while growth sectors showed mixed performance. "
            "Analysts continue to watch consumer spending and geopolitical risks for guidance."
        )
        article = clean_article(fallback)
        sentences, clean_sentences = preprocess(article)
        summary = summarize(sentences, clean_sentences, top_n=2)
        return jsonify({
            "title": "Demo Finance Update",
            "article": article,
            "summary": summary,
            "notice": "Could not fetch Yahoo Finance RSS feed. Using fallback demo text."
        })

    first = feed.entries[0]
    title = first.get("title", "Yahoo Finance Update")
    raw_article = first.get("summary") or first.get("description") or ""
    if not raw_article:
        link = first.get("link") or first.get("id")
        raw_article = fetch_article_text_from_url(link) if link else ""

    if not raw_article:
        raw_article = title

    article = clean_article(raw_article)
    sentences, clean_sentences = preprocess(article)
    summary = summarize(sentences, clean_sentences, top_n=2)

    return jsonify({
        "title": title,
        "article": article,
        "summary": summary,
        "notice": "Source: Yahoo Finance RSS"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

