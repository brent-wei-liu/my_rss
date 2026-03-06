# my-rss

A simple RSS crawler for [nitter.net/karpathy](https://nitter.net/karpathy/rss).

## Setup

```bash
poetry install
```

## Usage

```bash
poetry run crawl
```

Or directly:

```bash
poetry run python -m my_rss.crawler
```

## Output

Prints the feed title followed by each entry's title, link, and published date.
