import socket

SERVER_IP = "192.168.2.197"  
PORT = 23
BUFFER_SIZE = 1024

client_socket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)

try:
    client_socket.connect((SERVER_IP, PORT))

    print("Conectado ao servidor")
    response = client_socket.recv(BUFFER_SIZE)
    while True:
        
        print(response.decode())

        command = input("Digite um comando: ")

        client_socket.sendall(command.encode())

        if command.lower() == "exit":
            response = client_socket.recv(BUFFER_SIZE)

            print(response.decode())
            break

        response = client_socket.recv( BUFFER_SIZE)

        print(response.decode())

except Exception as e:
    print("Erro:", e)

finally:
    client_socket.close()