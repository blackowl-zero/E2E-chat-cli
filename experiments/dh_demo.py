from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey

"""

Key generation here :

"""


# Private key1 generation
private_key1 = X25519PrivateKey.generate()
# Public key1 generation
public_key1 = private_key1.public_key()
# private key2 generation
private_key2 = X25519PrivateKey.generate()
# Public key2 generation
public_key2 = private_key2.public_key()

# Shared secret generation here :

shared_secret1= private_key1.exchange(public_key2).hex()

shared_secret2= private_key2.exchange(public_key1).hex()


