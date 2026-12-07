import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("127.0.0.1", 12000))

filename = input("Enter file name: ")
client.sendall(filename.encode())
client.shutdown(socket.SHUT_WR)

response = client.makefile("rb").read()
print("From Server:", response.decode())
client.close()
