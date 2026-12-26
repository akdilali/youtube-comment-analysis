# YouTube Comment Analysis

A Streamlit app that downloads the comments of a YouTube video and analyses them.

**Live app:** https://youtube-comment-analysis.streamlit.app/

## What it does

1. Takes a YouTube video link.
2. Downloads the video's comments with `youtube-comment-downloader`.
3. Cleans the text (lowercasing, removing non-letter characters and English stop words with NLTK).
4. Runs sentiment analysis on the comments with `pysentimiento`.
5. Shows the results in a dashboard with Plotly charts, including the most frequent words and comment lengths.

## Run locally

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: .\venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

## Tests

The text cleaning and word counting live in `processing.py` and are covered by unit tests, which also run on GitHub Actions.

```bash
pip install pandas nltk pytest
python -m pytest
```

## Built with

Python, Streamlit, pandas, Plotly, NLTK, pysentimiento, youtube-comment-downloader
