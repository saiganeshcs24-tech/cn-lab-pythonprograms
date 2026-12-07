import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(("127.0.0.1", 12000))
server.listen(5)
print("The server is ready to receive")

while True:
    conn, addr = server.accept()
    with conn:
        filename = conn.makefile("rb").read().decode()
        try:
            with open(filename, "rb") as file:
                conn.sendall(file.read())
        except OSError:
            conn.sendall(b"File not found")
