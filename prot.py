
# Tcp farming this prevents the msgs to break.

def recv_exact(sock,n):
    buf=b""
    while len(buf)<n:
        chunk= sock.recv(n-len(buf))
        if not chunk:
            return None
        buf =buf +chunk
    return buf

def send_msg(sock,data):
    head=len(data).to_bytes(4,"big")
    sock.sendall(head+data)




def recv_msg(sock):
    head=recv_exact(sock,4)
    if head is None:
        return None
    lengh=int.from_bytes(head,"big")
    return recv_exact(sock,lengh)
