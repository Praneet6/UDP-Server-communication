import socket

def udp_server():
    host = '127.0.0.1'
    port = 6001

    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.bind((host, port))
    print(f"[*] UDP Server listening on {host}:{port}")

    while True:
        data, addr = s.recvfrom(1024)
        print(f"[+] Message from {addr}: {data.decode()}")
        s.sendto(b"Message received by server!", addr)

if __name__ == "__main__":
    udp_server()
