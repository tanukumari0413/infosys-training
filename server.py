
import socket

def start_server():

    # Create server socket
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    host = "127.0.0.1"
    port = 12345

    # Bind server with host and port
    server_socket.bind((host, port))

    # Listen for client connection
    server_socket.listen(1)

    print("Server is waiting for client...")

    # Accept client connection
    conn, addr = server_socket.accept()

    print("Connected to:", addr)

    # Receive message from client
    message = conn.recv(1024).decode('utf-8')

    print("Message from client:", message)

    # Send response to client
    response = "Hello Client! Connection Successful."

    conn.send(response.encode('utf-8'))

    # Close connection
    conn.close()
    server_socket.close()


if __name__ == "__main__":
    start_server()
