from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('basedata.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db_connection()

    rows = conn.execute('''
        SELECT 
            Libros.id,
            Libros.titulo,
            Libros.autor,
            Libros.anio,
            Libros.categoria,
            Libros.imagen,
            Personas.nombre,
            Personas.apellido,
            Personas.dni
        FROM Libros
        INNER JOIN Personas
            ON Libros.persona_id = Personas.id
    ''').fetchall()

    conn.close()
    return render_template('index.html', rows=rows)

if __name__ == '__main__':
    app.run(debug=True)