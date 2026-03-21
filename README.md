# wazzap

A minimal TCP-based multi-user chat application written in Python. A relay server broadcasts messages between all connected clients in real time.

## How it works

- **Server** (`relay_server.py`) — listens on port `9999`, accepts multiple connections, and relays each message to all other connected clients. Each client gets its own thread.
- **Client** (`relay_client.py`) — connects to the server, uses a background thread to receive incoming messages while the main thread handles user input.

## Getting started

### Run the server

```bash
python relay_server.py
```

The server binds to `0.0.0.0:9999` and is ready to accept connections.

### Run the client

```bash
python relay_client.py
```

After connecting, you will be prompted for a username. Then just type to chat. Other connected users will see your messages prefixed with your username.

### Commands

| Command  | Description        |
|----------|--------------------|
| `/quit`  | Disconnect cleanly |

## Remote access

The client currently connects via a [Pinggy](https://pinggy.io) tunnel, which lets you expose the local server over the internet without port forwarding. Update `server_address` in `relay_client.py` to point to your server's address.

## Requirements

- Python 3.x (no third-party packages needed — uses only `socket` and `threading` from the standard library)