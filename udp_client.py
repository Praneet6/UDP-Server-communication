import socket

def udp_client():
    host = '127.0.0.1'
    port = 6001

    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    message = input("Enter message to send: ")

    s.sendto(message.encode(), (host, port))
    data, _ = s.recvfrom(1024)
    print(f"[+] Server response: {data.decode()}")
    s.close()

if __name__ == "__main__":
    udp_client()
