#Ayelen Rojas Comision E - 2do cuatrimestre 2025

import socket
import sqlite3
from datetime import datetime

#configuracion inicial
HOST = '127.0.0.1' #Direccion ip del localhost
PORT = 5000        #Puerto para la conexion
DB_NAME = 'chat_DB.db'

def server_init():
    #confirguaricon del socket
    #AF_INET se utiliza para direcciones IPv4
    #SOCK_STREAM se utiliza para el protocolo TCP
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM) 
    
    try:
        server_socket.bind((HOST, PORT)) #asignar la direccion y puerto al socket
        server_socket.listen(1) #el servidor puede escuchar hasta 5 conexiones entrantes
        print(f"Servidor escuchando en {HOST}:{PORT}")
        return server_socket
    except OSError as e:
        print(f"Error al iniciar el servidor: {e}")
        print(f"Es posible que el puerto {PORT} ya esté en uso.")
        server_socket.close()
        return None
    
def save_message_to_db(message, client_ip):
    try:
        conn = sqlite3.connect(DB_NAME) #conexion ala BD
        cursor = conn.cursor() #para ejecutar comandos SQL
        fecha_envio = datetime.now().strftime('%Y-%m-%d %H:%M:%S') #obtener la fecha y hora actual
        cursor.execute(
            "INSERT INTO messages (contenido, fecha_envio, ip_cliente) VALUES (?, ?, ?)",  
            (message, fecha_envio, client_ip)     
        )
        conn.commit() #guardar los cambios
        conn.close()
        return fecha_envio
    except sqlite3.Error as e:
        print(f"Error al guardar en la bbdd: {e}")
        return None
    
def handle_client_connection(server_socket):
    while True:
        try:
            conn, addr = server_socket.accept() #aceptar una conexion entrante
            print(f"\nNueva conexion de {addr[0]}:  {addr[1]}")
                
            with conn:
                while True:
                    data= conn.recv(1024) #recv lee hasta 1024 bites de datos del cliente
                    if not data:
                        print(f"Conexion cerrada por {addr[0]} se ha desconectado.")
                        break
                    message_received = data.decode('utf-8') #decodificar los datos recibidos 
                    print(f"Mensaje recibido de {addr[0]}: {message_received}")
                        
                    timestamp = save_message_to_db(message_received, addr[0])
                    if timestamp:
                        response = f"Mensaje recibido y guardado en la BD a las {timestamp}"
                        conn.sendall(response.encode('utf-8')) #enviar respuesta al cliente
                    else:
                        response = "Error al guardar el mensaje en la BD."
                        conn.sendall(response.encode('utf-8'))
        except KeyboardInterrupt:
        # Permite detener el servidor con Ctrl+C
            print("\n Servidor detenido por el usuario.")
            break
        except Exception as e:
            print(f"Ocurrió un error inesperado: {e}")
            break
            
def main():
    socket_server = server_init()
    
    if socket_server:
        handle_client_connection(socket_server)
        socket_server.close()
        print("Servidor cerrado.")
        
        print("El servidor ha finalizado")
if __name__ == "__main__":
    main()