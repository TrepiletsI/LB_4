import socket

HOST = "127.0.0.1"
PORT = 50000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    print("File server is running...")

    while True:
        conn, addr = s.accept()
        print(f"Client connected: {addr}")

        with conn:
            # читання імені файла
            filename = conn.recv(1024).decode()
            conn.sendall(b"OK")  # підтвердження

            print("Receiving file:", filename)

            with open(filename, "wb") as f:
                while True:
                    data = conn.recv(4096)
                    if not data:
                        break
                    f.write(data)

            print(f"File '{filename}' saved.")
