from flask import Flask, render_template, request
from database import get_connection

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/search")
def search():

    keyword = request.args.get("q", "").strip().lower()

    if keyword == "":
        return render_template(
            "results.html",
            keyword="",
            results=[]
        )

    keywords = keyword.split()

    conn = get_connection()

    if conn is None:
        return "Database Connection Failed"

    cursor = conn.cursor()

    placeholders = ",".join(["%s"] * len(keywords))

    query = f"""
        SELECT
            d.title,
            d.url,
            d.description,
            SUM(dtf.frequency) AS score

        FROM document d

        JOIN document_term_frequency dtf
        ON d.id = dtf.document_id

        JOIN term t
        ON t.id = dtf.term_id

        WHERE LOWER(t.word) IN ({placeholders})

        GROUP BY
            d.id,
            d.title,
            d.url,
            d.description

        ORDER BY score DESC;
    """

    cursor.execute(query, keywords)

    results = cursor.fetchall()

    # Save Search History
    cursor.execute(
        """
        INSERT INTO search_history(keyword)
        VALUES(%s);
        """,
        (keyword,)
    )

    conn.commit()

    cursor.close()
    conn.close()

    return render_template(
        "results.html",
        keyword=keyword,
        results=results
    )


@app.route("/history")
def history():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            keyword,
            searched_at
        FROM search_history
        ORDER BY searched_at DESC;
    """)

    history = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "history.html",
        history=history
    )


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(
        debug=True
    )