import socket

def start_client():
    host = '127.0.0.1'
    port = 55555

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        # Yahan space zaroori hai 'except' ke baad
        client.connect((host, port))
        print("Connected to Server! (Type 'bye' to exit)")
    except ConnectionRefusedError:
        print("Server abhi chalu nahi hai. Pehle server.py run karein.")
        return

    while True:
        # Message bhejein
        msg = input("You (Client): ")
        client.send(msg.encode('utf-8'))
        
        if msg.lower() == 'bye':
            break

        # Server ka reply sunein
        reply = client.recv(1024).decode('utf-8')
        print(f"Server: {reply}")

    client.close()

if __name__ == "__main__":
    start_client()