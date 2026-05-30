import socket

SERVER_IP = "192.168.2.197"
PORT = 12345
SERVER_ADDRESS = (SERVER_IP, PORT)
BUFFER_SIZE = 1024
client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
while True:
    try:
        message = input("Digite uma mensagem: ")
        message_bytes = message.encode()

        client_socket.sendto(message_bytes, SERVER_ADDRESS)

        response_bytes, _ = client_socket.recvfrom(BUFFER_SIZE)
        response = response_bytes.decode()

        print("Server: ", response)
        print('*'* 20)
    except Exception as e:
        print("Error: ", e)