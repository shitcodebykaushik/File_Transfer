import socket
import os

def send_file(server_host, server_port, file_path):
    if not os.path.isfile(file_path):
        print(f"File not found: {file_path}")
        return

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        client_socket.connect((server_host, server_port))

        file_name = os.path.basename(file_path)
        client_socket.sendall(file_name.encode())

        with open(file_path, 'rb') as f:
            while chunk := f.read(4096):
                client_socket.sendall(chunk)

        print(f"File {file_name} sent to {server_host}:{server_port}")

if __name__ == "__main__":
    server_host = input("Enter server IP: ")
    server_port = int(input("Enter server port: "))
    file_path = input("Enter path to file: ")
    send_file(server_host, server_port, file_path)