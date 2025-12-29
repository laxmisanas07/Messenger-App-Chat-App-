import socket

def start_server():
    # IP aur Port define karein
    host = '127.0.0.1' # Localhost (Apka apna computer)
    port = 55555

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((host, port))
    server.listen()

    print(f"Server chalu hai... Listening on {host}:{port}")

    # Client ko accept karein
    client, address = server.accept()
    print(f"Connected with {str(address)}")

    while True:
        # Client se message receive karein
        msg = client.recv(1024).decode('utf-8')
        if msg.lower() == 'bye':
            print("Client ne chat band kar di.")
            break
        print(f"Client: {msg}")

        # Wapas reply karein
        reply = input("You (Server): ")
        client.send(reply.encode('utf-8'))

    client.close()

if __name__ == "__main__":
    start_server()