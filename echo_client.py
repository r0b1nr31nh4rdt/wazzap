import socket

print("Client: Starting...")

try:
    # Create a socket
    client_socket = socket.socket()
    print("Client: Socket created")

    # Server address (localhost means this computer) and port
    server_address = ('127.0.0.1', 9999)

    print(f"Client: Connecting to {server_address[0]}:{server_address[1]}...")
    # Connect to the server
    client_socket.connect(server_address)
    print("Client: Connected!")

    # Send a message (must be encoded to bytes)
    message = "Hi server, it's me Mario!"
    client_socket.sendall(message.encode('utf-8'))
    print(f"Client: Sent: '{message}'")

    # Print the received message
    data_received = client_socket.recv(1024)
    if data_recieved:
        message = data_received.decode('utf-8')
        print(f"Client: Data received: {message}")

    # Close the connection
    client_socket.close()
    print("Client: Connection closed")

except socket.error as err:
    print(f"Client: Failed to connect or send. Is server running? Error: {err}")
except Exception as e:
    print(f"Client: An error occured: {e}")