from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives import hashes


me_private_key,sender_private_key=X25519PrivateKey.generate(),X25519PrivateKey.generate()
me_public_key,sender_public_key=me_private_key.public_key(),sender_private_key.public_key()

secret1=me_private_key.exchange(sender_public_key)
secret2=sender_private_key.exchange(me_public_key)



def derive_key(secret):

    options= HKDF(algorithm=hashes.SHA256(), length=32,salt=None,info=b"e2echat beta")
    return options.derive(secret)



key1=derive_key(secret1)
key2=derive_key(secret2)

if key1==key2:
    print("OK.")
print(key1==secret1)
