import sqlite3
from flask import Flask, render_template, request

app = Flask(__name__)
DB = "whichcard.db"


def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn


def get_categories():
    conn = get_db()
    rows = conn.execute("SELECT id, category_name FROM categories ORDER BY category_name").fetchall()
    conn.close()
    return rows


def best_cards(category_id, spend):
    try:
        newSpend = float(spend.strip())
    except ValueError: 
        newSpend = 0.0

    conn = get_db()
    rows = conn.execute(
        """
        SELECT cards.card_name, cards.issuer, cards.point_value_cents,
               COALESCE(reward_rules.rate_bps, cards.base_rate_bps) AS rate_bps
        FROM cards
        LEFT JOIN reward_rules
               ON reward_rules.card_id = cards.id
              AND reward_rules.category_id = ?
        ORDER BY COALESCE(reward_rules.rate_bps, cards.base_rate_bps) * cards.point_value_cents DESC
        """,
        (category_id,),
    ).fetchall()
    conn.close()

    results = []
    for r in rows:
        rate = r["rate_bps"] * r["point_value_cents"] / 100
        rewards = newSpend *  rate / 100 
        results.append({
            "card_name": r["card_name"],
            "issuer": r["issuer"],
            "rate": f"{rate:.2f}%",
            "rewards": f"${rewards:.2f}", 
        }
        )
    return results


@app.route("/", methods=["GET", "POST"])
def index():
    categories = get_categories()
    results = None
    picked = None
    spend = ""

    if request.method == "POST":
        picked = int(request.form["category"])
        spend = request.form.get("spend", "")
        results = best_cards(picked, spend)

    return render_template("index.html", categories=categories, results=results, picked=picked, spend=spend)


if __name__ == "__main__":
    app.run(debug=True)
