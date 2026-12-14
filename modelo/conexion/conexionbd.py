import psycopg
import os

from psycopg.rows import dict_row
from dotenv import load_dotenv


class ConexionBD:

    def __init__(self):
        self.conexion = None

    def conectar(self):

        try:

            load_dotenv(
                dotenv_path=".env",
                override=True
            )
            self.conexion = psycopg.connect(
                host=os.getenv("DB_HOST"),
                port=os.getenv("DB_PORT"),
                dbname=os.getenv("DB_NAME"),
                user=os.getenv("DB_USER"),
                password=os.getenv("DB_PASSWORD"),
                row_factory=dict_row,
                connect_timeout=5
            )

            print("✅ Conexión exitosa")

            return True

        except Exception as e:

            print("❌ ERROR:", e)

            return False

    def desconectar(self):

        if self.conexion:
            self.conexion.close()

    def obtener_conexion(self):

        return self.conexion