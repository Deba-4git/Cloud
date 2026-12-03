import os
import pymysql
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

MYSQL_HOST = os.getenv("MYSQL_HOST", "127.0.0.1")
MYSQL_PORT = int(os.getenv("MYSQL_PORT", "3307"))
MYSQL_USER = os.getenv("MYSQL_USER", "appuser")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD", "root")
MYSQL_DATABASE = os.getenv("MYSQL_DATABASE", "devdb")


def get_connection():
    return pymysql.connect(
        host=MYSQL_HOST, port=MYSQL_PORT, user=MYSQL_USER,
        password=MYSQL_PASSWORD, database=MYSQL_DATABASE,
        charset="utf8mb4", connect_timeout=5,
        cursorclass=pymysql.cursors.DictCursor,
    )


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/customers", methods=["POST"])
def add_customer():
    data = request.get_json(silent=True) or {}
    name = (data.get("full_name") or "").strip()
    email = (data.get("email") or "").strip()
    if not name or not email:
        return jsonify(error="Name and email are required."), 400

    try:
        conn = get_connection()
        try:
            with conn.cursor() as cur:
                cur.execute(
                    """INSERT INTO customers (full_name, email, phone, city, notes)
                       VALUES (%s, %s, %s, %s, %s)""",
                    (name, email, data.get("phone"), data.get("city"), data.get("notes")),
                )
                new_id = cur.lastrowid
            conn.commit()
        finally:
            conn.close()
        return jsonify(message="Customer saved.", customer_id=new_id), 201
    except pymysql.MySQLError as e:
        return jsonify(error=f"Database error: {e}"), 500


@app.route("/api/customers", methods=["GET"])
def list_customers():
    try:
        conn = get_connection()
        try:
            with conn.cursor() as cur:
                cur.execute(
                    """SELECT customer_id, full_name, email, phone, city
                       FROM customers ORDER BY customer_id DESC LIMIT 10"""
                )
                rows = cur.fetchall()
        finally:
            conn.close()
        return jsonify(rows)
    except pymysql.MySQLError as e:
        return jsonify(error=f"Database error: {e}"), 500


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=4000, debug=True)
