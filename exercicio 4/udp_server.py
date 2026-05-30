import socket

SERVER_IP = '0.0.0.0'
PORT = 12345
BUFFER_SIZE = 1024

server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server_socket.bind((SERVER_IP, PORT))

while True:
    try:
        request_bytes, client_adress = server_socket.recvfrom(BUFFER_SIZE)
        print("*" * 20)
        print("Client adress: ", client_adress)

        request = request_bytes.decode()
        print("Client:", request)
        
        response = "Mensagem recebida"
        response_bytes = response.encode()

        server_socket.sendto(response_bytes, client_adress)
    except Exception as e:
        print("Error: ", e)