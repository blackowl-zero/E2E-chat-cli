import os

from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305

# genarate a rand Key.

rand_key = ChaCha20Poly1305.generate_key()

# makes the tool with rand key.

key_make = ChaCha20Poly1305(rand_key)

# rand value so the message never looks the same do not reuse with the same key or the security will break.)

nonce = os.urandom(12)

msg = "Hi friend!".encode()

"""
encrypt-decrypt

"""
msg_encrypted = key_make.encrypt(nonce, msg, None)



msg_decrypt = key_make.decrypt(nonce, msg_encrypted, None)


print(msg_decrypt.decode())
