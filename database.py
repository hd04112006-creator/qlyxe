import sqlite3

STATUS_IN = "Đang gửi"
STATUS_OUT = "Đã ra"

REPORT_PENDING = "Chờ xử lý"
REPORT_IN_PROGRESS = "Đang xử lý"
REPORT_DONE = "Đã xử lý"


def connect():
    return sqlite3.connect("vehicle.db")


# ==============================
# TẠO BẢNG
# ==============================
def tao_bang():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS vehicles(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        plate TEXT,
        type TEXT,
        time_in TEXT,
        time_out TEXT,
        status TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT,
        role TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS reports(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        plate TEXT,
        note TEXT,
        time_reported TEXT,
        status TEXT,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
    """)

    # Migration: Fix legacy corrupted statuses if any
    cursor.execute("UPDATE vehicles SET status=? WHERE status LIKE 'Ä%'", (STATUS_IN,))
    cursor.execute("UPDATE vehicles SET status=? WHERE status LIKE 'ÄÃ£%'", (STATUS_OUT,))

    conn.commit()

    # seed default users
    _seed_user(cursor, "admin", "admin123", "admin")
    _seed_user(cursor, "khach", "123456", "customer")

    conn.commit()
    conn.close()


def _seed_user(cursor, username, password, role):
    cursor.execute("SELECT id FROM users WHERE username=?", (username,))
    if cursor.fetchone() is None:
        cursor.execute(
            "INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
            (username, password, role),
        )


# ==============================
# ĐĂNG NHẬP
# ==============================
def lay_nguoi_dung(username, password):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, username, role FROM users WHERE username=? AND password=?",
        (username, password),
    )
    row = cursor.fetchone()

    conn.close()
    return row


# ==============================
# THÊM XE VÀO
# ==============================
def them_xe(plate, type_vehicle, time_in, status):
    conn = connect()
    cursor = conn.cursor()

    # kiểm tra xe đang gửi chưa
    cursor.execute("""
    SELECT * FROM vehicles
    WHERE plate=? AND status=?
    """, (plate, STATUS_IN))

    exists = cursor.fetchone()

    if exists:
        print("Xe này đang gửi trong bãi")
        conn.close()
        return

    cursor.execute("""
    INSERT INTO vehicles (plate, type, time_in, status)
    VALUES (?, ?, ?, ?)
    """, (plate, type_vehicle, time_in, status))

    conn.commit()
    conn.close()

    print("Đã thêm xe")


# ==============================
# XE ĐANG GỬI
# ==============================
def lay_xe_dang_gui():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM vehicles
    WHERE status=?
    ORDER BY id DESC
    """, (STATUS_IN,))

    rows = cursor.fetchall()

    conn.close()

    return rows


# ==============================
# XE RA
# ==============================
def xe_ra(plate, time_out):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE vehicles
    SET time_out=?, status=?
    WHERE plate=? AND status=?
    """, (time_out, STATUS_OUT, plate, STATUS_IN))

    conn.commit()
    conn.close()


# ==============================
# BÁO LỖI
# ==============================
def them_bao_loi(user_id, plate, note, time_reported, status=REPORT_PENDING):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO reports (user_id, plate, note, time_reported, status)
    VALUES (?, ?, ?, ?, ?)
    """, (user_id, plate, note, time_reported, status))

    conn.commit()
    conn.close()


def lay_bao_loi():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT r.id, u.username, r.plate, r.time_reported, r.note, r.status
    FROM reports r
    JOIN users u ON r.user_id = u.id
    ORDER BY r.id DESC
    """)

    rows = cursor.fetchall()
    conn.close()
    return rows


def lay_bao_loi_theo_khach(user_id):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, plate, time_reported, note, status
    FROM reports
    WHERE user_id=?
    ORDER BY id DESC
    """, (user_id,))

    rows = cursor.fetchall()
    conn.close()
    return rows


def cap_nhat_trang_thai_bao_loi(report_id, status):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE reports
    SET status=?
    WHERE id=?
    """, (status, report_id))

    conn.commit()
    conn.close()

