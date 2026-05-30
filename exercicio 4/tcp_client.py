import socket

SERVER_IP = "192.168.2.197"
PORT = 12345
BUFFER_SIZE = 1024

while True:
    try:
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.connect((SERVER_IP, PORT))

        message = input("Digite uma mensagem: ")
        message_bytes = message.encode()
        client_socket.send(message_bytes)
        
        response_bytes = client_socket.recv(BUFFER_SIZE)
        response = response_bytes.decode()

        print("Server: ", response)
        print('*'* 20)
    except Exception as e:
        print("Error: ", e)
    finally:
        client_socket.close()

