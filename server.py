import socket
import threading
from datetime import datetime

HOST = "127.0.0.1"
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

username = input("Enter your name: ")


def get_time():
    return datetime.now().strftime("%H:%M")


def receive():
    while True:
        try:
            message = client.recv(1024).decode()
            if message == "NAME":
                client.send(username.encode())
            else:
                print(message)
        except:
            print("Disconnected from server.")
            client.close()
            break


def write():
    while True:
        text = input()
        if text.lower() == "exit":
            client.close()
            break
        message = f"[{get_time()}] {username}: {text}"
        try:
            client.send(message.encode())
        except:
            break


threading.Thread(target=receive, daemon=True).start()
write()