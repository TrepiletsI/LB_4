import socket
import os

HOST = "127.0.0.1"
PORT = 50000

filename = "test_file1.txt"

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))

    # надсилання імені файлу
    s.sendall(filename.encode())
    s.recv(1024)

    # надсилання файлу
    with open(filename, "rb") as f:
        data = f.read(4096)
        while data:
            s.sendall(data)
            data = f.read(4096)

print("File sent!")
