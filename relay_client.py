import socket
import threading

print("Client: Starting...")

def receive_messages(client_socket):
    while True:
        data_received = client_socket.recv(1024)
        if not data_received:
            break
        print(f"Client: Message received: {data_received.decode('utf-8')}")
    print("Client: Connection closed by server")

try:
    # Coennect to the server
    client_socket = socket.socket()
    # server_address = ('192.168.2.192', 9999)
    server_address = ('rkfmu-178-142-30-250.a.free.pinggy.link', 40767)
    client_socket.connect(server_address)
    print("Client: Connected!")

    # Receive in an own thread
    thread = threading.Thread(target=receive_messages, args=(client_socket,))
    thread.daemon = True  # Thread endet wenn Hauptprogramm endet
    thread.start()

    # Send in main thread
    while True:
        message = input()
        if message == "/quit":
            break
        if not message:
            break
        client_socket.sendall(message.encode('utf-8'))


except socket.error as err:
    print(f"Client: Socket error: {err}")
except KeyboardInterrupt:
    print("\nClient: Disconnecting...")
finally:
    client_socket.close()