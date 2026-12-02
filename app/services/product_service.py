
from app.database import get_connection


# 1. Lấy toàn bộ danh sách sản phẩm
def get_all_products():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT MASP, TENSP, MOTA, GIA,
               HINHANH, SOLUONG, TRANGTHAI
        FROM SANPHAM
        ORDER BY MASP DESC
    """)

    rows = cursor.fetchall()

    products = []

    for row in rows:
        products.append({
            "masp": row[0],
            "tensp": row[1],
            "mota": row[2],
            "gia": row[3],
            "hinhanh": row[4],
            "soluong": row[5],
            "trangthai": row[6]
        })

    cursor.close()
    conn.close()

    return products


# 2. Thêm sản phẩm
def add_product(tensp, mota, gia, soluong):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO SANPHAM
        (TENSP, MOTA, GIA, SOLUONG, TRANGTHAI)
        VALUES (?, ?, ?, ?, N'Đang bán')
    """, (tensp, mota, gia, soluong))

    conn.commit()

    cursor.close()
    conn.close()


# 3. Lấy thông tin một sản phẩm
def get_product_by_id(masp):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT MASP, TENSP, MOTA, GIA, SOLUONG
        FROM SANPHAM
        WHERE MASP = ?
    """, (masp,))

    row = cursor.fetchone()

    cursor.close()
    conn.close()

    if row is None:
        return None

    return {
        "masp": row[0],
        "tensp": row[1],
        "mota": row[2],
        "gia": row[3],
        "soluong": row[4]
    }


# 4. Cập nhật sản phẩm
def update_product(masp, tensp, mota, gia, soluong):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE SANPHAM
        SET TENSP = ?,
            MOTA = ?,
            GIA = ?,
            SOLUONG = ?
        WHERE MASP = ?
    """, (tensp, mota, gia, soluong, masp))

    conn.commit()

    affected = cursor.rowcount

    cursor.close()
    conn.close()

    return affected > 0


# 5. Xóa sản phẩm
def delete_product(masp):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM SANPHAM
        WHERE MASP = ?
    """, (masp,))

    conn.commit()

    affected = cursor.rowcount

    cursor.close()
    conn.close()

    return affected > 0
