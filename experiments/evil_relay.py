import socket
import threading
import sys
sys.path.append(".")
import prot
import crypto

#* The relay wants to steal the public keys.




# TCP socket and listenner

server = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server.bind(("127.0.0.1",5000))
server.listen()

# set up the 2 clients and read bytes to see if the client disconnected


conn1,addr1 =server.accept()
print("connect1, ",addr1)
conn2,addr2 =server.accept()
print("connect2 ",addr2)

# sends the msg and dispalay what the relay sees.


def forward(from_conn,to_conn):
    while True:

        data= from_conn.recv(4096)
        if not data:
            print ("closed !")
            break
        to_conn.sendall(data)
        print("The relay sees:", data)



mitsos_private=crypto.X25519PrivateKey.generate()
mitsos_public=mitsos_private.public_key().public_bytes_raw()
a=prot.recv_msg(conn1)
b=prot.recv_msg(conn2)
prot.send_msg(conn1,mitsos_public)
prot.send_msg(conn2,mitsos_public)


# connects 1 and 2.

connect1= threading.Thread (target=forward,args=(conn1,conn2)).start()
connect2= threading.Thread (target=forward,args=(conn2,conn1)).start()


