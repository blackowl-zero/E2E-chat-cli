import os
from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305
from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey, X25519PublicKey
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives import hashes
import hashlib


# encrypts the text and make a key for you

def encrypt(key,text):
    nonce = os.urandom(12)
    key_to_crypto=key
    key_make = ChaCha20Poly1305(key_to_crypto)
    data = key_make.encrypt(nonce, text.encode(), None)
    return nonce+data

# decrypt the text and returns the clear text to the receiver

def decrypt(key,data):
    key_to_crypto=key
    key_make = ChaCha20Poly1305(key_to_crypto)
    nonce=data[:12]
    text=key_make.decrypt(nonce,data[12:],None)

    return text.decode()

# compares the key

def derive_key(my_private,their_public_bytes):
    their_public=X25519PublicKey.from_public_bytes(their_public_bytes)
    secret=my_private.exchange(their_public)
    options=HKDF(algorithm=hashes.SHA256(),length=32,salt=None,info=b"e2echat beta")
    return options.derive(secret)

def sefty_numb(my_public_bytes,their_public_bytes):
    first,second=sorted([my_public_bytes,their_public_bytes])
    digest=hashlib.sha256(first+second).hexdigest()
    return digest[:16]




# testing:


if __name__ == "__main__":
    pass








