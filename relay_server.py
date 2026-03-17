import socket
import threading

clients = []

print("Server starting")


def handle_client(client_connection):
    while True:
        # Receive data (up to 1024 bytes)
        # While the connection is established recv is waiting
        data_received = client_connection.recv(1024)

        # On closing the connection recv() is empty
        if not data_received:
            break

        # Decode the bytes back into a string
        message = data_received.decode('utf-8')
        print(f"Server: Received: '{message}'")

        # Send the message to all clients in the list (actual max 2)
        for client in clients:
            if client != client_connection:
                client.sendall(data_received)
    clients.remove(client_connection)
    client_connection.close()


try:
    # Create a Socket
    server_socket = socket.socket()
    print("Server: Socket created")

    server_address = ("0.0.0.0", 9999)
    print(f"Server: Binding to {server_address[0]}:{server_address[1]}...")
    # Attach the socket to the address and port
    server_socket.bind(server_address)

    # Start listening for incoming connections (allow 1 waiting connection)
    server_socket.listen(5)  # bis zu 5 wartende Verbindungen

    while True:
        client_connection, client_address = server_socket.accept()

        if len(clients) >= 2: # Set the max value of clients
            # Decline connection and inform client about the reason
            client_connection.sendall("Server full!".encode('utf-8'))
            client_connection.close()
            continue

        clients.append(client_connection)
        thread = threading.Thread(target=handle_client, args=(client_connection,))
        thread.start()


except socket.error as err:
    print(f"Server: Socket error: {err}")
except Exception as e:
    print(f"Server: An error occured: {e}")
