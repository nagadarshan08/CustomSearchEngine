# 🔍 Custom Search Engine

A custom web search engine built using Python, Flask, PostgreSQL, BeautifulSoup, and NLTK.

---

## Features

- Web Crawling
- HTML Parsing
- Metadata Extraction
- NLP (Tokenization & Stop Word Removal)
- Word Frequency Indexing
- PostgreSQL Database
- Multi-Keyword Search
- Search History
- Modern Responsive UI

---

## Technologies Used

- Python
- Flask
- PostgreSQL
- BeautifulSoup
- Requests
- NLTK
- HTML
- CSS

---

## Project Structure

```
CustomSearchEngine
│
├── app.py
├── crawler.py
├── database.py
├── config.py
├── requirements.txt
├── README.md
├── urls.txt
│
├── sql
│   └── schema.sql
│
├── templates
│   ├── index.html
│   ├── results.html
│   ├── history.html
│   └── about.html
│
└── static
    └── style.css
```

---

## Installation

Clone the project

```
git clone <repository-url>
```

Create virtual environment

```
python -m venv venv
```

Activate

Windows

```
venv\Scripts\activate
```

Install packages

```
pip install -r requirements.txt
```

Create PostgreSQL database

```
custom_search_engine
```

Execute

```
sql/schema.sql
```

Run crawler

```
python crawler.py
```

Run Flask

```
python app.py
```

Open browser

```
http://127.0.0.1:5000
```

---

## Database Tables

- document
- term
- document_term_frequency
- search_history

---

## Developed By

Custom Search Engine Project