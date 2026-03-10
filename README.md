# File Transfer Utility

A simple Python-based file transfer utility that allows you to send and receive files over a local network using sockets.

## Features
- Transfer files between two computers on the same network.
- Lightweight and easy to use.
- No need for USB drives or cloud services.

---

## User Guide

### Installation
1. Install the package from PyPI:
   ```bash
   pip install file-transfer
   ```

### Usage

#### Start the Server
Run the following command to start the server:
```bash
start-server
```
The server will listen for incoming file transfers.

#### Send a File
Run the following command to send a file:
```bash
send-file
```
You will be prompted to enter:
- The server's IP address.
- The server's port (default: 5001).
- The path to the file you want to send.

---

## Developer Guide

### Setting Up the Project
1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/file-transfer.git
   ```
2. Navigate to the project directory:
   ```bash
   cd file-transfer
   ```
3. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Running Locally
- Start the server:
  ```bash
  python file_transfer/server.py
  ```
- Send a file:
  ```bash
  python file_transfer/client.py
  ```

### Building the Package
1. Build the package:
   ```bash
   python -m build
   ```
2. The distribution files will be in the `dist/` directory.

### Publishing to PyPI
1. Install `twine`:
   ```bash
   pip install twine
   ```
2. Upload the package:
   ```bash
   python -m twine upload dist/*
   ```

---

## License
This project is licensed under the MIT License. See the LICENSE file for details.