import requests
from bs4 import BeautifulSoup
from collections import Counter
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from psycopg2.extras import execute_batch

from database import get_connection

# -----------------------------
# Load URLs
# -----------------------------
try:
    with open("urls.txt", "r") as file:
        urls = [line.strip() for line in file if line.strip()]
except FileNotFoundError:
    print("urls.txt not found!")
    exit()

stop_words = set(stopwords.words("english"))

conn = get_connection()

if conn is None:
    print("Database connection failed.")
    exit()

cursor = conn.cursor()

print("=" * 70)
print("CUSTOM SEARCH ENGINE CRAWLER")
print("=" * 70)

for url in urls:

    print(f"\nCrawling: {url}")

    # Skip already indexed URLs
    cursor.execute(
        "SELECT id FROM document WHERE url=%s;",
        (url,)
    )

    if cursor.fetchone():
        print("Already Indexed")
        continue

    try:

        response = requests.get(
            url,
            timeout=10,
            headers={
                "User-Agent":
                "Mozilla/5.0"
            }
        )

        if response.status_code != 200:
            print("Failed:", response.status_code)
            continue

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        # -----------------------------
        # Metadata
        # -----------------------------

        title = "No Title"

        if soup.title:
            title = soup.title.get_text(strip=True)

        description = ""
        keywords = ""

        meta_desc = soup.find(
            "meta",
            attrs={"name": "description"}
        )

        if meta_desc:
            description = meta_desc.get(
                "content",
                ""
            )

        meta_key = soup.find(
            "meta",
            attrs={"name": "keywords"}
        )

        if meta_key:
            keywords = meta_key.get(
                "content",
                ""
            )

        # -----------------------------
        # Remove unwanted tags
        # -----------------------------

        for tag in soup([
            "script",
            "style",
            "noscript"
        ]):
            tag.decompose()

        text = soup.get_text(
            separator=" ",
            strip=True
        ).lower()

        # -----------------------------
        # NLP
        # -----------------------------

        words = word_tokenize(text)

        filtered_words = [

            word

            for word in words

            if word.isalpha()

            and word not in stop_words

        ]

        frequencies = Counter(filtered_words)

        # -----------------------------
        # Insert Document
        # -----------------------------

        cursor.execute("""
            INSERT INTO document
            (
                url,
                title,
                description,
                keywords
            )
            VALUES
            (
                %s,
                %s,
                %s,
                %s
            )
            RETURNING id;
        """,
        (
            url,
            title,
            description,
            keywords
        ))

        document_id = cursor.fetchone()[0]

        # -----------------------------
        # Batch Insert Terms
        # -----------------------------

        term_data = [
            (word,)
            for word in frequencies.keys()
        ]

        execute_batch(
            cursor,
            """
            INSERT INTO term(word)
            VALUES(%s)
            ON CONFLICT(word)
            DO NOTHING;
            """,
            term_data
        )

        # -----------------------------
        # Document-Term Frequency
        # -----------------------------

        frequency_rows = []

        for word, freq in frequencies.items():

            cursor.execute(
                """
                SELECT id
                FROM term
                WHERE word=%s;
                """,
                (word,)
            )

            term_id = cursor.fetchone()[0]

            frequency_rows.append(
                (
                    document_id,
                    term_id,
                    freq
                )
            )

        execute_batch(
            cursor,
            """
            INSERT INTO
            document_term_frequency
            (
                document_id,
                term_id,
                frequency
            )
            VALUES
            (
                %s,
                %s,
                %s
            );
            """,
            frequency_rows
        )

        conn.commit()

        print("Indexed Successfully")
        print("Title :", title)
        print("Unique Terms :", len(frequencies))

    except Exception as e:

        conn.rollback()

        print("Error:", e)

cursor.close()
conn.close()

print("\n" + "=" * 70)
print("CRAWLING COMPLETED")
print("=" * 70)