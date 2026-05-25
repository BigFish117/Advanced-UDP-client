#!/usr/bin/env python3
import argparse
import socket
import sys

def main():
#Receptionist (argparse)
    #Initialize parser to handle cli imports
    parser = argparse.ArgumentParser(description = "Advanced UDP Client")

    #add two arguments: -t for target ip and -p for port
    parser.add_argument("-t", "--target", help = "The target IP Address", required = True)
    parser.add_argument("-p", "--port", help = "The Target Port", type = int, required = True)

    #grab arguments form terminal
    args = parser.parse_args()

    #store in variables for easy use
    target_host = args.target
    target_port = args.port

    print(f"[*] Sending to {target_host} on port {target_port}...")

    #2 The safety net (try/except)
    try:
        #3 context manager
        #'with' ensures socket closes automatically when done
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client:

            client.settimeout(5) 

            #send request
            request = f"GET / HTTP/1.1\r\nHost: {target_host}:{target_port}\r\n\r\n"
            client.send(request.encode())

            #receive response
            data, addr = client.recvfrom(4096)

            #code jumps here if anything crashes
    except Exception as e:
        print(f"[-] Connection failed: {e}")
        sys.exit()

if __name__ == "__main__":
    main()
