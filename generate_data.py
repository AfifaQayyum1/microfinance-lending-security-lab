import sqlite3
import random
from datetime import date, timedelta

DB_NAME = "database.db"

random.seed(42)

first_names = [
    "Ayesha", "Fatima", "Zainab", "Maryam", "Hira",
    "Ali", "Ahmed", "Usman", "Hamza", "Bilal",
    "Sara", "Noor", "Sana", "Amna", "Iqra",
    "Hassan", "Umar", "Danish", "Saad", "Raza",
    "Mahnoor", "Areeba", "Maham", "Abdullah", "Zoya"
]

last_names = [
    "Khan", "Ahmed", "Malik", "Shah", "Iqbal",
    "Raza", "Ali", "Hussain", "Siddiqui", "Abbasi"
]

conn = sqlite3.connect(DB_NAME)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS borrowers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL,
    identity_number TEXT UNIQUE NOT NULL,
    phone TEXT NOT NULL,
    bank_name TEXT NOT NULL,
    bank_account TEXT NOT NULL,
    loan_amount REAL NOT NULL,
    loan_status TEXT NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS repayments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    borrower_id INTEGER NOT NULL,
    payment_date TEXT NOT NULL,
    amount REAL NOT NULL,
    status TEXT NOT NULL,
    FOREIGN KEY (borrower_id) REFERENCES borrowers(id)
)
""")

# Generate records only when database is empty
cursor.execute("SELECT COUNT(*) FROM borrowers")
count = cursor.fetchone()[0]

if count == 0:
    for i in range(1, 26):
        name = (
            first_names[i - 1] + " " +
            random.choice(last_names)
        )

        identity = f"DEMO-ID-{i:04d}"
        phone = f"0300-TEST-{i:04d}"
        bank_account = f"TEST-ACCOUNT-{i:06d}"

        loan_amount = random.choice(
            [20000, 30000, 40000, 50000, 75000]
        )

        loan_status = random.choice(
            ["Active", "Completed", "Pending"]
        )

        cursor.execute("""
        INSERT INTO borrowers
        (full_name, identity_number, phone, bank_name,
         bank_account, loan_amount, loan_status)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            name, identity, phone, "Sample Bank",
            bank_account, loan_amount, loan_status
        ))

        borrower_id = cursor.lastrowid

        for payment in range(1, 4):
            payment_date = (
                date(2026, 1, 1) +
                timedelta(days=30 * payment)
            ).isoformat()

            amount = round(loan_amount / 3, 2)

            cursor.execute("""
            INSERT INTO repayments
            (borrower_id, payment_date, amount, status)
            VALUES (?, ?, ?, ?)
            """, (
                borrower_id,
                payment_date,
                amount,
                "Paid" if payment < 3 else "Scheduled"
            ))

    conn.commit()
    print("25 sample borrowers generated successfully!")

else:
    print(f"Database already contains {count} borrowers.")

cursor.execute("SELECT COUNT(*) FROM borrowers")
print("Total borrowers:", cursor.fetchone()[0])

cursor.execute("SELECT COUNT(*) FROM repayments")
print("Total repayment records:", cursor.fetchone()[0])

conn.close()
print("Database generation complete.")
