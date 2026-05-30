import socket
import subprocess

HOST = '0.0.0.0'
PORT = 23
BUFFER_SIZE = 1024
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(1)

print(f"======== Servidor Telnet aguardando conexões na porta {PORT} ==========")
try:
    while True:
            client_socket, client_adress = server_socket.accept()
            print("*" * 20)
            print("Client adress: ", client_adress)
            client_socket.sendall(b"$ ")

            while True:
                data_bytes = client_socket.recv(BUFFER_SIZE)
                if not data_bytes:
                    client_socket.close()
                    break

                data = data_bytes.decode('utf-8').strip()

                if data.lower() == 'exit':
                    client_socket.sendall("Encerrando sessao".encode())
                    client_socket.close()
                    break

                if data:
                    print(f'[Executando]: {data}')
                    try:
                        output = subprocess.check_output(data, shell=True, stderr=subprocess.STDOUT)
                    except subprocess.CalledProcessError as e:
                        output = e.output
                    
                    client_socket.sendall(output + b'\n$ ')
                else:
                    client_socket.sendall(b"$ ")
        
except Exception as e:
    print("Erro na conexão: ", e)
finally:
    server_socket.close()