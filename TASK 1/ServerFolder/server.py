import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("192.168.100.85", 6000))

server.listen()
print("Server is running... Waiting for client")

conn, addr = server.accept()

client_msg = conn.recv(1024).decode()
print("Client:", client_msg)

conn.send("I am Server.".encode())

client_msg = conn.recv(1024).decode()
print("Client:", client_msg)

conn.send("Nice to meet you too!".encode())

conn.close()
server.close()


