import socket
import sys

def whois(domain):
    server = "whois.verisign-grs.com"   # works for .com and .net
    port = 43

    # open a connection
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((server, port))
    s.send((domain + "\r\n").encode("utf-8"))

    # read response
    response = b""
    while True:
        data = s.recv(4096)
        if not data:
            break
        response += data
    s.close()

    return response.decode("utf-8", errors="ignore")

if len(sys.argv) < 2:
    print("Usage: python3 whois_domain.py example.com")
    sys.exit(1)

domain = sys.argv[1]
print(f"WHOIS for {domain}\n")
print(whois(domain))
