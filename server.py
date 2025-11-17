import socket
import threading

HOST = "20.197.50.224"   # Listen on all network interfaces
PORT = 5050        # You can change this if needed

clients = []       # List to store connected clients

def handle_client(conn, addr):
    print(f"[NEW CONNECTION] {addr} connected")
    clients.append(conn)

    while True:
        try:
            msg = conn.recv(1024)
            if not msg:
                break

            # Broadcast message to all other clients
            for client in clients:
                if client != conn:
                    client.send(msg)

        except:
            break

    print(f"[DISCONNECTED] {addr} left")
    clients.remove(conn)
    conn.close()

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()

    print(f"[STARTED] Server running on port {PORT}")

    while True:
        conn, addr = server.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()

start_server()
