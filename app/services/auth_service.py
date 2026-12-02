
import re
from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

from app.database import get_connection


def validate_email(email):
    pattern = r"^[\w.+-]+@[\w-]+\.[\w.-]+$"
    return re.match(pattern, email) is not None



def register_user(full_name, email, password):
    full_name = full_name.strip()
    email = email.strip().lower()

    if not full_name:
        return False, "Vui lòng nhập họ tên."

    if not validate_email(email):
        return False, "Email không hợp lệ."

    if len(password) < 8:
        return False, "Mật khẩu phải có ít nhất 8 ký tự."

    connection = None

    try:
        connection = get_connection()

        if connection is None:
            return False, "Không thể kết nối cơ sở dữ liệu."

        cursor = connection.cursor()

        # Kiểm tra database hiện tại
        cursor.execute("SELECT DB_NAME()")
        database_name = cursor.fetchone()[0]
        print("Database đang sử dụng:", database_name)

        # Kiểm tra email đã tồn tại
        cursor.execute(
            """
            SELECT MATK
            FROM dbo.TAIKHOAN
            WHERE EMAIL = ?
            """,
            (email,)
        )

        if cursor.fetchone():
            return False, "Email đã được sử dụng."

        # Mã hóa mật khẩu
        password_hash = generate_password_hash(password)

        # Thêm tài khoản vào database
        cursor.execute(
            """
            INSERT INTO dbo.TAIKHOAN
                (HOTEN, EMAIL, MATKHAU, VAITRO, TRANGTHAI)
            VALUES (?, ?, ?, 'CUSTOMER', 1)
            """,
            (full_name, email, password_hash)
        )

        connection.commit()

        print("Đăng ký tài khoản thành công:", email)

        return True, "Đăng ký tài khoản thành công."

    except Exception as error:
        if connection is not None:
            connection.rollback()

        print("LỖI ĐĂNG KÝ CHI TIẾT:", repr(error))

        return False, "Có lỗi xảy ra khi đăng ký. Vui lòng thử lại."

    finally:
        if connection is not None:
            connection.close()



def login_user(email, password):
    email = email.strip().lower()

    connection = get_connection()

    if connection is None:
        return None

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT MATK, HOTEN, EMAIL,
                   MATKHAU, VAITRO, TRANGTHAI
            FROM dbo.TAIKHOAN
            WHERE EMAIL = ?
            """,
            (email,)
        )

        user = cursor.fetchone()

        if user is None:
            return None

        if not user[5]:
            return None

        if not check_password_hash(user[3], password):
            return None

        return {
            "id": user[0],
            "name": user[1],
            "email": user[2],
            "role": user[4]
        }

    except Exception as error:
        print("Lỗi đăng nhập:", error)
        return None

    finally:
        connection.close()
