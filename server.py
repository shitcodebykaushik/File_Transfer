import socket
import os

def start_server(host='0.0.0.0', port=5001, save_dir='received_files'):
    os.makedirs(save_dir, exist_ok=True)

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.bind((host, port))
        server_socket.listen(1)
        print(f"Server listening on {host}:{port}")

        conn, addr = server_socket.accept()
        with conn:
            print(f"Connection established with {addr}")

            file_name = conn.recv(1024).decode()
            file_path = os.path.join(save_dir, file_name)

            with open(file_path, 'wb') as f:
                while True:
                    data = conn.recv(4096)
                    if not data:
                        break
                    f.write(data)

            print(f"File received and saved as {file_path}")

if __name__ == "__main__":
    start_server()