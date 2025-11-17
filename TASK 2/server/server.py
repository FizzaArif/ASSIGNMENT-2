from xmlrpc.server import SimpleXMLRPCServer

def greet(name):
    return f"Hello {name}, this is the server!"

server = SimpleXMLRPCServer(("0.0.0.0", 8000))
server.register_function(greet, "greet")

print("Server is running and waiting for requests...")
server.serve_forever()
