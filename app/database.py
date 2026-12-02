
import pyodbc
from config import Config


def get_connection():
    connection_string = (
        f"DRIVER={{{Config.DB_DRIVER}}};"
        f"SERVER={Config.DB_SERVER};"
        f"DATABASE={Config.DB_NAME};"
        f"Trusted_Connection={Config.DB_TRUSTED_CONNECTION};"
        "Encrypt=yes;"
        "TrustServerCertificate=yes;"
    )

    try:
        connection = pyodbc.connect(
            connection_string,
            timeout=5
        )
        return connection

    except pyodbc.Error as error:
        print("Lỗi kết nối SQL Server:", error)
        return None
