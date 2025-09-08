#Ayelen Rojas Comision E - 2do cuatrimestre 2025

import socket

#Configuración del cliente
HOST = '127.0.0.1'   
PORT = 5000      

def client_init(): #inicialización del cliente
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        print(f"Intentando conectar al servidor en {HOST}:{PORT}...")
        client_socket.connect((HOST, PORT))
        print(f"Conectado al servidor. Escribe 'exit' para salir.")
        
        while True:
            mensaje = input("Escribe tu mensaje (o 'exit' para salir): ")
            
            # --- 1. Verificamos la condición de salida ANTES de enviar ---
            # Usamos .lower() para que funcione con 'exit', 'Exit', 'EXIT', etc.
            if mensaje.lower() == 'exit':
                print("Cerrando la conexión...")
                break # 2. Esta es la instrucción clave para salir del bucle.
            
            # --- 3. Si no es 'exit', enviamos el mensaje ---
            if mensaje:
                # Codificamos el mensaje a bytes para enviarlo
                client_socket.sendall(mensaje.encode('utf-8'))
                
                # Esperamos y mostramos la respuesta del servidor
                respuesta_servidor = client_socket.recv(1024)
                print(f"Servidor > {respuesta_servidor.decode('utf-8')}")
            
    except ConnectionRefusedError: #manejo de errores
        print("No se pudo conectar al servidor.")
    except Exception as e:
        print(f"Ocurrió un error: {e}")
    finally:
        print("Conexión cerrada.")
        client_socket.close()

if __name__ == "__main__":
    client_init()   