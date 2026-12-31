import os
import sqlite3
from functools import wraps

from dotenv import load_dotenv

from flask import (
    Flask, render_template, request,
    redirect, url_for, session, flash, jsonify
)
from werkzeug.security import generate_password_hash, check_password_hash

load_dotenv()

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("LAB_SECRET_KEY")

if not app.config["SECRET_KEY"]:
    raise RuntimeError("LAB_SECRET_KEY must be configured.")

# INTENTIONALLY WEAK SESSION CONFIGURATION
# Local security assessment lab only. Fix during Task 3.
app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SECURE=False,
    SESSION_COOKIE_SAMESITE="Lax",
)

DB_NAME = "fixed_database.db"


def get_db():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_app_database():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
    """)

    user = conn.execute(
        "SELECT id FROM users WHERE username = ?", ("admin",)
    ).fetchone()

    if user is None:
        password = os.environ.get("LAB_ADMIN_PASSWORD")

        if not password:
            conn.close()
            raise RuntimeError(
                "LAB_ADMIN_PASSWORD must be configured for initial setup."
            )

        conn.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)",
            ("admin", generate_password_hash(password))
        )

    conn.commit()
    conn.close()


def login_required(view):
    @wraps(view)
    def wrapped_view(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return wrapped_view


@app.route("/")
def index():
    if "user_id" in session:
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        conn = get_db()
        user = conn.execute(
            "SELECT * FROM users WHERE username = ?", (username,)
        ).fetchone()
        conn.close()

        if user and check_password_hash(user["password_hash"], password):
            session.clear()
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            return redirect(url_for("dashboard"))

        flash("Invalid username or password.")

    return render_template("login.html")


@app.route("/logout")
@login_required
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/dashboard")
@login_required
def dashboard():
    conn = get_db()
    user_id = session["user_id"]
    search = request.args.get("search", "").strip()

    query = """
        SELECT borrowers.*
        FROM borrowers
        JOIN borrower_access
          ON borrowers.id = borrower_access.borrower_id
        WHERE borrower_access.user_id = ?
    """
    params = [user_id]

    if search:
        query += " AND borrowers.full_name LIKE ?"
        params.append(f"%{search}%")

    query += " ORDER BY borrowers.id"
    borrowers = conn.execute(query, params).fetchall()

    total = conn.execute("""
        SELECT COUNT(*)
        FROM borrowers
        JOIN borrower_access
          ON borrowers.id = borrower_access.borrower_id
        WHERE borrower_access.user_id = ?
    """, (user_id,)).fetchone()[0]

    active = conn.execute("""
        SELECT COUNT(*)
        FROM borrowers
        JOIN borrower_access
          ON borrowers.id = borrower_access.borrower_id
        WHERE borrower_access.user_id = ?
          AND borrowers.loan_status = 'Active'
    """, (user_id,)).fetchone()[0]

    conn.close()
    return render_template(
        "dashboard.html", borrowers=borrowers,
        total=total, active=active, search=search
    )


@app.route("/register", methods=["GET", "POST"])
@login_required
def register():
    if request.method == "POST":
        try:
            full_name = request.form.get("full_name", "").strip()
            identity = request.form.get("identity_number", "").strip()
            phone = request.form.get("phone", "").strip()
            bank_name = request.form.get("bank_name", "").strip()
            bank_account = request.form.get("bank_account", "").strip()
            loan_amount = float(request.form.get("loan_amount", 0))

            if not all([
                full_name, identity, phone,
                bank_name, bank_account
            ]):
                flash("Please complete all fields.")
                return render_template("register.html")

            if loan_amount <= 0 or loan_amount > 1000000:
                flash("Enter a valid sample loan amount.")
                return render_template("register.html")

            conn = get_db()
            conn.execute("""
                INSERT INTO borrowers
                (full_name, identity_number, phone, bank_name,
                 bank_account, loan_amount, loan_status)
                VALUES (?, ?, ?, ?, ?, ?, 'Pending')
            """, (
                full_name, identity, phone, bank_name,
                bank_account, loan_amount
            ))
            borrower_id = conn.execute(
                "SELECT last_insert_rowid()"
            ).fetchone()[0]
            conn.execute(
                "INSERT INTO borrower_access (user_id, borrower_id) "
                "VALUES (?, ?)",
                (session["user_id"], borrower_id)
            )
            conn.commit()
            conn.close()

            flash("Sample borrower added successfully.")
            return redirect(url_for("dashboard"))

        except (ValueError, sqlite3.IntegrityError):
            flash("Invalid information or duplicate identity number.")

    return render_template("register.html")


@app.route("/borrower/<int:borrower_id>")
@login_required
def borrower_detail(borrower_id):
    conn = get_db()
    access = conn.execute(
        "SELECT 1 FROM borrower_access "
        "WHERE user_id = ? AND borrower_id = ?",
        (session["user_id"], borrower_id)
    ).fetchone()

    if access is None:
        exists = conn.execute(
            "SELECT 1 FROM borrowers WHERE id = ?", (borrower_id,)
        ).fetchone()
        conn.close()
        return ("Borrower not found", 404) if exists is None else ("Forbidden", 403)

    borrower = conn.execute(
        "SELECT * FROM borrowers WHERE id = ?", (borrower_id,)
    ).fetchone()
    repayments = conn.execute(
        "SELECT * FROM repayments WHERE borrower_id = ?",
        (borrower_id,)
    ).fetchall()
    conn.close()

    return render_template(
        "borrower.html", borrower=borrower, repayments=repayments
    )


@app.route("/api/borrowers/<int:borrower_id>")
@login_required
def borrower_api(borrower_id):
    conn = get_db()
    access = conn.execute(
        "SELECT 1 FROM borrower_access "
        "WHERE user_id = ? AND borrower_id = ?",
        (session["user_id"], borrower_id)
    ).fetchone()

    if access is None:
        exists = conn.execute(
            "SELECT 1 FROM borrowers WHERE id = ?", (borrower_id,)
        ).fetchone()
        conn.close()
        if exists is None:
            return jsonify({"error": "Borrower not found"}), 404
        return jsonify({"error": "Forbidden"}), 403

    borrower = conn.execute(
        "SELECT * FROM borrowers WHERE id = ?", (borrower_id,)
    ).fetchone()
    repayments = conn.execute(
        "SELECT payment_date, amount, status FROM repayments "
        "WHERE borrower_id = ?", (borrower_id,)
    ).fetchall()

    result = dict(borrower)
    result["repayment_history"] = [dict(row) for row in repayments]
    conn.close()
    return jsonify(result)




init_app_database()


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
