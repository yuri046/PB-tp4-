import socket

SERVER_IP = '0.0.0.0'
PORT = 12345
BUFFER_SIZE = 1024

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((SERVER_IP, PORT))
server_socket.listen(1)

while True:
    try:
        client_socket, client_adress = server_socket.accept()
        print("*" * 20)
        print("Client adress: ", client_adress)

        request_bytes = client_socket.recv(BUFFER_SIZE)
        request = request_bytes.decode()

        print("Client:", request)
        response = "Mensagem recebida"
        response_bytes = response.encode()

        client_socket.send(response_bytes)
    except Exception as e:
        print("Error: ", e)
    finally:
        client_socket.close()