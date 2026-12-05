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
    query = "SELECT * FROM users WHERE username = ?"
    cursor.execute(query, (username,)) 
    return str(cursor.fetchall())

@app.route('/ping')
def hacer_ping():
    host = request.args.get('host')
    subprocess.call(["ping", "-c", "1", host])
    return "Comando ejecutado"

@app.route('/descargar')
def descargar_archivo():
    filename = request.args.get('file')
    base_dir = "/var/www/uploads/"
    nombre_seguro = os.path.basename(filename)
    ruta_final = os.path.abspath(os.path.join(base_dir, nombre_seguro))
    base_dir_abs = os.path.abspath(base_dir)
    
    if not ruta_final.startswith(base_dir_abs):
        return "Acceso denegado", 403
        
    return send_file(ruta_final)

def procesar_archivo_bash(nombre_archivo):
    os.system(f"cat {nombre_archivo}")

if __name__ == '__main__':
    app.run(debug=False)
