import psycopg

try:
    conn = psycopg.connect(
        host="localhost",
        port="5000",
        dbname="BDEMPRESA",
        user="postgres",
        password="ADMIN"
    )

    print("✅ Conexión exitosa")
    conn.close()

except Exception as e:
    print("❌ Error:", e)