import xmlrpc.client

print("Requesting remote method from server...")


server = xmlrpc.client.ServerProxy("http://127.0.0.1:8000/")
result = server.greet("Ali")

print("Response from Server:", result)
