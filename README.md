# Finance Analyzer

A web application that fetches financial news from Yahoo Finance and automatically summarizes articles using NLP techniques.

## Features

- 📰 **Real-time News Fetching** - Retrieves latest financial news from Yahoo Finance RSS feed
- 🤖 **AI Summarization** - Uses TF-IDF vectorization to extract key sentences
- 🧹 **Text Preprocessing** - NLTK-based tokenization and stopword removal
- 🌐 **Web Interface** - Clean Flask-based UI for viewing news summaries

## Tech Stack

- **Backend**: Flask
- **NLP**: NLTK, scikit-learn
- **Web Scraping**: BeautifulSoup, requests, feedparser
- **Frontend**: HTML/CSS

## Installation

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Run the Flask app:
   ```bash
   python app.py
   ```
2. Open your browser and navigate to `http://localhost:5000`
3. View summarized financial news articles

## Project Structure

```
Finance_Analyzer/
├── app.py                 # Flask application entry point
├── requirements.txt       # Python dependencies
├── src/
│   ├── preprocess.py     # Text preprocessing module
│   └── summarizer.py     # Text summarization module
└── templates/
    └── index.html        # Web UI
```

## Requirements

See [requirements.txt](requirements.txt) for all dependencies.

## License

MIT
