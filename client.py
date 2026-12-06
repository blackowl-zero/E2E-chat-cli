import socket
import threading
import crypto
import prot
from cryptography.exceptions import InvalidTag

sock = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
sock.connect(("127.0.0.1",5000))
print("connected to relay.")



my_private=crypto.X25519PrivateKey.generate()

my_public_byte=my_private.public_key().public_bytes_raw()

prot.send_msg(sock,my_public_byte)

their_public_byte=prot.recv_msg(sock)

key=crypto.derive_key(my_private,their_public_byte)
safe_numb=crypto.sefty_numb(my_public_byte,their_public_byte)
print("safety number: ",safe_numb)
# receives data and check if integrity breaks.

def receive():
    while True:
        data = prot.recv_msg(sock)
        if data is None:
            print("The relay has closed !")
            break
        try:
            print ("sender: ",crypto.decrypt(key,data))
        except InvalidTag:
            print("messege is broken !")

threading.Thread(target=receive).start()


# Type the msg here:

while True:
    msg=input()
    prot.send_msg(sock,crypto.encrypt(key,msg))
