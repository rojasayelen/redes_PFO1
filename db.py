#Ayelen Rojas Comision E - 2do cuatrimestre 2025

import sqlite3
import os

DB_NAME = 'chat_DB.db'

def create_BD():
    if os.path.exists(DB_NAME):
        print(f"La BD `{DB_NAME}` ya existe.")
    
    try:
        conn = sqlite3.connect(DB_NAME) #conexion ala BD
        cursor = conn.cursor() #para ejecutar comandos SQL
        #definicion de los campos de la tabla
        cursor.execute('''   
                CREATE TABLE messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                contenido TEXT NOT NULL,
                fecha_envio TEXT NOT NULL,
                ip_cliente TEXT NOT NULL    
            )
        ''')
        conn.commit() #guardar los cambios
        print(f"BD `{DB_NAME}` creada exitosamente.")
        
    except sqlite3.Error as e:
        print(f"Error al conectar a la BD: {e}")
    
    finally:
        if conn:
            conn.close() #cerrar la conexion a la BD

if __name__ == "__main__":
    create_BD()