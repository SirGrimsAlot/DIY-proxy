import socket
from socket import socket
from socket import AF_INET
from socket import SOCK_STREAM
from socket import getaddrinfo
from socket import AF_UNSPEC
from socket import AI_PASSIVE
import threading
import request_parser

HOST = '127.0.0.1'
PORT = 8888
server = None
    
    
    

#TODO handle_request_to_server
def handle_request_to_server(host, port, request):
    with socket(AF_INET, SOCK_STREAM) as des:
        des.connect((host, port))
        des.sendall(request)
        ret_data = des.recv(1024)
        while True:
            try:
                ret_data = ret_data + des.recv(1024)
            except:
                break
            
        des.close()
    return ret_data

#TODO extract_request_data
def extract_host_port_request(request:bytes):
    host_string_start = request.find(b'Host:') + len(b'Host:')
    host_string_end = request.find(b'\r\n', host_string_start)
    host_string = request[host_string_start:host_string_end].decode('utf-8')
    webserver_pos = host_string.find("/")
    if webserver_pos == -1:
        webserver_pos = len(host_string)
    port_pos = host_string.find(":")
    if port_pos == -1 or webserver_pos < port_pos:
        req_port = 80
        req_host = host_string[:webserver_pos]
    else:
        req_port = int((host_string[(port_pos + 1):])[:webserver_pos - port_pos - 1])
        req_host = host_string[:port_pos]
    
    return req_host,req_port
        

def handle_client_request(client_socket:socket):
    request = b''
    client_socket.setblocking(False)
    
    while True:
        try:
            data = client_socket.recv(1024)
            request = request + data
            
        except:
            break    
    req_host, req_port = extract_host_port_request(request)
    return_data = handle_request_to_server(req_host, req_port, request)
    client_socket.sendall(return_data)
    client_socket.close()
    
    return
    
    
    
for res in getaddrinfo(HOST, PORT, AF_UNSPEC, SOCK_STREAM, 0, AI_PASSIVE):
    af, socktype, proto, canonname, sa = res
    try:
        server = socket(af, socktype, proto)
    except OSError as msg:
        server = None
        continue
    try:
        server.bind(sa)
        server.listen(10)
    except OSError as msg:
        server.close()
        server = None
        continue
    break
    
while True:
    client_socket, addr = server.accept()
    client_handler = threading.Thread(target=handle_client_request, args = (client_socket,))
    client_handler.start()
        
    