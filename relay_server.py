import socket
import threading

clients = {}

print("Server starting")

def handle_client(client_connection):

    # Get Username
    client_connection.sendall("Enter your username: ".encode())
    username = client_connection.recv(1024).decode().strip()
    clients[client_connection] = username

    # Welcome
    other_users = [u for u in clients.values() if u != username]
    if other_users:
        user_list = ", ".join(other_users)
        client_connection.sendall(f"Hello {username}! with you in the chat are: {user_list}\n".encode())
    else:
        client_connection.sendall(f"Hello {username}! you are alone in the chat.\n".encode())

    while True:
        # Receive data (up to 1024 bytes)
        # While the connection is established recv is waiting
        data_received = client_connection.recv(1024)

        # On closing the connection recv() is empty
        if not data_received:
            break

        # Decode the bytes back into a string
        # message = data_received.decode('utf-8')
        message = f"{username}: {data_received.decode('utf-8')}"
        print(f"Server: Received: '{message}'")

        # Send the message to all clients in the list (actual max 2)
        for client in clients:
            if client != client_connection:
                client.sendall(message.encode('utf-8'))

    del clients[client_connection]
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
    server_socket.listen(5)  # up to 5 waiting connections

    while True:
        client_connection, client_address = server_socket.accept()
        thread = threading.Thread(target=handle_client, args=(client_connection,))
        thread.start()

except socket.error as err:
    print(f"Server: Socket error: {err}")
except Exception as e:
    print(f"Server: An error occured: {e}")
