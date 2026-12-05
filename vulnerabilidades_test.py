import sqlite3
import os
import subprocess
from flask import Flask, request, send_file

app = Flask(__name__)

# --------------------------------------------------
@app.route('/usuario')
def obtener_usuario():
    username = request.args.get('username')
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE username = '" + username + "'"
    cursor.execute(query) 
    return str(cursor.fetchall())

@app.route('/ping')
def hacer_ping():
    host = request.args.get('host')
    subprocess.call("ping -c 1 " + host, shell=True)
    return "Comando ejecutado"

@app.route('/descargar')
def descargar_archivo():
    filename = request.args.get('file')
    ruta = os.path.join("/var/www/uploads/", filename)
    return send_file(ruta)

def procesar_archivo_bash(nombre_archivo):
    os.system(f"cat {nombre_archivo}")

if __name__ == '__main__':
    app.run(debug=True)