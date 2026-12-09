
import socket

def start_client():

    # Create client socket
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    host = "127.0.0.1"
    port = 12345

    # Connect to server
    client_socket.connect((host, port))

    print("Connected to server!")

    # Send message to server
    message = "Hello, Server!"

    client_socket.send(message.encode('utf-8'))

    # Receive response from server
    response = client_socket.recv(1024).decode('utf-8')

    print("Response from server:", response)

    # Close connection
    client_socket.close()


if __name__ == "__main__":
    start_client()
