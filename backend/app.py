
from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
from datetime import date

app = Flask(__name__)
CORS(app)

DB_NAME = "kas_kelas.db"


def connect_db():
    db = sqlite3.connect(DB_NAME)
    db.row_factory = sqlite3.Row
    return db


def init_db():
    db = connect_db()
    cursor = db.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            npm TEXT NOT NULL UNIQUE,
            class_name TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS payments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            month TEXT NOT NULL,
            amount INTEGER NOT NULL DEFAULT 10000,
            status TEXT NOT NULL DEFAULT 'Belum Bayar',
            paid_at TEXT,
            FOREIGN KEY(student_id) REFERENCES students(id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT NOT NULL,
            description TEXT NOT NULL,
            amount INTEGER NOT NULL,
            transaction_date TEXT NOT NULL
        )
    """)

    students = [
        ("Rakha Gardika", "202343501542", "R7T"),
        ("Abdan Mamlukan Maishio", "202343501562", "R7T"),
        ("Felix Christian", "202343501544", "R7T")
    ]

    for student in students:
        cursor.execute(
            "INSERT OR IGNORE INTO students (name, npm, class_name) VALUES (?, ?, ?)",
            student
        )

    current_month = date.today().strftime("%Y-%m")

    cursor.execute("SELECT id FROM students")
    for student in cursor.fetchall():
        cursor.execute("""
            INSERT OR IGNORE INTO payments (student_id, month, amount)
            VALUES (?, ?, 10000)
        """, (student["id"], current_month))

    db.commit()
    db.close()


@app.route("/api/login", methods=["POST"])
def login():
    data = request.get_json() or {}
    username = data.get("username", "")
    password = data.get("password", "")

    if password != "123456":
        return jsonify({"message": "Password salah"}), 401

    if username == "bendahara":
        return jsonify({
            "message": "Login berhasil",
            "user": {"name": "Bendahara", "role": "bendahara"}
        })

    if username == "siswa":
        return jsonify({
            "message": "Login berhasil",
            "user": {"name": "Siswa", "role": "siswa"}
        })

    return jsonify({"message": "Username tidak ditemukan"}), 401


@app.route("/api/students", methods=["GET"])
def get_students():
    db = connect_db()
    rows = db.execute("SELECT * FROM students ORDER BY name").fetchall()
    db.close()
    return jsonify([dict(row) for row in rows])


@app.route("/api/students", methods=["POST"])
def add_student():
    data = request.get_json() or {}

    name = data.get("name", "").strip()
    npm = data.get("npm", "").strip()
    class_name = data.get("class_name", "R7T").strip()

    if not name or not npm:
        return jsonify({"message": "Nama dan NPM wajib diisi"}), 400

    db = connect_db()
    try:
        cursor = db.execute("""
            INSERT INTO students (name, npm, class_name)
            VALUES (?, ?, ?)
        """, (name, npm, class_name))

        student_id = cursor.lastrowid
        current_month = date.today().strftime("%Y-%m")

        db.execute("""
            INSERT INTO payments (student_id, month, amount)
            VALUES (?, ?, 10000)
        """, (student_id, current_month))

        db.commit()
        return jsonify({"message": "Siswa berhasil ditambahkan"})
    except sqlite3.IntegrityError:
        return jsonify({"message": "NPM sudah terdaftar"}), 400
    finally:
        db.close()


@app.route("/api/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    db = connect_db()
    db.execute("DELETE FROM payments WHERE student_id = ?", (student_id,))
    db.execute("DELETE FROM students WHERE id = ?", (student_id,))
    db.commit()
    db.close()
    return jsonify({"message": "Data siswa berhasil dihapus"})


@app.route("/api/payments", methods=["GET"])
def get_payments():
    db = connect_db()
    rows = db.execute("""
        SELECT payments.id, students.name, students.npm,
               payments.month, payments.amount,
               payments.status, payments.paid_at
        FROM payments
        JOIN students ON students.id = payments.student_id
        ORDER BY students.name
    """).fetchall()
    db.close()
    return jsonify([dict(row) for row in rows])


@app.route("/api/payments/<int:payment_id>/pay", methods=["PUT"])
def pay_payment(payment_id):
    db = connect_db()
    db.execute("""
        UPDATE payments
        SET status = 'Lunas', paid_at = ?
        WHERE id = ?
    """, (date.today().isoformat(), payment_id))
    db.commit()
    db.close()
    return jsonify({"message": "Pembayaran berhasil dicatat"})


@app.route("/api/transactions", methods=["GET"])
def get_transactions():
    db = connect_db()
    rows = db.execute("""
        SELECT * FROM transactions
        ORDER BY transaction_date DESC, id DESC
    """).fetchall()
    db.close()
    return jsonify([dict(row) for row in rows])


@app.route("/api/transactions", methods=["POST"])
def add_transaction():
    data = request.get_json() or {}

    transaction_type = data.get("type")
    description = data.get("description", "").strip()
    amount = data.get("amount")
    transaction_date = data.get("transaction_date") or date.today().isoformat()

    if transaction_type not in ["Pemasukan", "Pengeluaran"]:
        return jsonify({"message": "Jenis transaksi tidak valid"}), 400

    if not description or not amount:
        return jsonify({"message": "Keterangan dan nominal wajib diisi"}), 400

    try:
        amount = int(amount)
        if amount <= 0:
            raise ValueError()
    except (ValueError, TypeError):
        return jsonify({"message": "Nominal harus berupa angka positif"}), 400

    db = connect_db()
    db.execute("""
        INSERT INTO transactions (type, description, amount, transaction_date)
        VALUES (?, ?, ?, ?)
    """, (transaction_type, description, amount, transaction_date))
    db.commit()
    db.close()

    return jsonify({"message": "Transaksi berhasil ditambahkan"})


@app.route("/api/summary", methods=["GET"])
def get_summary():
    db = connect_db()

    students = db.execute(
        "SELECT COUNT(*) AS total FROM students"
    ).fetchone()["total"]

    paid = db.execute("""
        SELECT COALESCE(SUM(amount), 0) AS total
        FROM payments WHERE status = 'Lunas'
    """).fetchone()["total"]

    other_income = db.execute("""
        SELECT COALESCE(SUM(amount), 0) AS total
        FROM transactions WHERE type = 'Pemasukan'
    """).fetchone()["total"]

    expenses = db.execute("""
        SELECT COALESCE(SUM(amount), 0) AS total
        FROM transactions WHERE type = 'Pengeluaran'
    """).fetchone()["total"]

    unpaid = db.execute("""
        SELECT COUNT(*) AS total
        FROM payments WHERE status = 'Belum Bayar'
    """).fetchone()["total"]

    db.close()

    total_income = paid + other_income

    return jsonify({
        "total_students": students,
        "total_income": total_income,
        "total_expenses": expenses,
        "balance": total_income - expenses,
        "unpaid": unpaid
    })


if __name__ == "__main__":
    init_db()
    print("Server KAS KELAS berjalan di http://127.0.0.1:5000")
    app.run(debug=True, port=5000)
