import socket

def start_client():
    # Create a client socket
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Get the local machine name
    host = socket.gethostname()
    port = 12345

    # Connect to the server
    client_socket.connect((host, port))

    # Send a message to the server
    message = "Hello, Server!"
    client_socket.send(message.encode('utf-8'))

    # Receive a response from the server
    response = client_socket.recv(1024).decode('utf-8')
    print("Response from server:", response)

    # Close the connection
    client_socket.close()


# Start the client
if __name__ == "__main__":
    start_client()