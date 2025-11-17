import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("192.168.100.85", 6000))

client.send("I am Client.".encode())

server_msg = client.recv(1024).decode()
print("Server:", server_msg)

client.send("Nice to meet you!".encode())

server_msg = client.recv(1024).decode()
print("Server:", server_msg)

client.close()











