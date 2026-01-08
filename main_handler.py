import socket
import threading
import request_parser

HOST = '127.0.0.1'
PORT = 8888

class request:
    host = ""
    port = 0
    
    
    

#TODO handle_request_to_server

#TODO extract_request_data
def extract_host_port_request(request):
    host_string_start = request.find(b'Host:') + len(b'Host:')
    host_string_end = request.find(b'\r\n', host_string_start)
    host_string = request[host_string_start:host_string_end].decode('utf-8')
    webserver_pos = host_string.find("/")
    if webserver_pos == -1:
        webserver_pos = len(host_string)
    port_pos = req_host.find(":")
    if port_pos == -1 or webserver_pos < port_pos:
        req_port = 80
        req_host = host_string[:webserver_pos]
    else:
        req_port = int((host_string[(port_pos + 1):])[:webserver_pos - port_pos - 1])
        req_host = host_string[:port_pos]
    
    return req_host,req_port
        

def handle_client_request(client_socket):
    request = b''
    client_socket.setblocking(False)
    
    while True:
        try:
            data = client_socket.recv(1024)
            request = request + data
            
        except:
            break    
    req_host, req_port = extract_host_port_request(request)
    
    return
    
    
    
    
    
    

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen(10)
    
    while True:
        client_socket, addr = s.accept()
        
        client_handler = threading.Thread(target=handle_client_request, args = (client_socket,))
        client_handler.start()
        
    