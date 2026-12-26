import nltk


def pytest_configure(config):
    for resource in ("stopwords", "punkt", "punkt_tab"):
        nltk.download(resource, quiet=True)
