from flask import Flask
import mysql.connector
import time

app = Flask(__name__)

def conectar_db():
    while True:
        try:
            conn = mysql.connector.connect(
                host="db",
                user="root",
                password="root",
                database="testdb"
            )
            return conn
        except:
            print("Esperando la base de datos...")
            time.sleep(2)

@app.route("/")
def hola():
    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute("SELECT 'Hola desde MySQL' ")
    resultado = cursor.fetchone()
    return f"Hola mundo | {resultado[0]}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)