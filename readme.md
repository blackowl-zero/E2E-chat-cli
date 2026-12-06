# E2E Chat

A small end to end encrypted chat that runs in the terminal.
I made it to learn how encryption in chat apps actually works.

This is a learning project. I'm not responsible if you use it for anything serious.

## What it does

- Two people chat through a relay server.
- Messages are encrypted on the client before they leave.
- The relay just passes bytes around. It can not read the messages.
- If someone changes a message on the way the client notices it.

## How it works

```
client A  ---> relay ---> client B
```

1. Each client makes a key pair.
2. They send the public keys,through the relay.
3. They combine it then the chat can dispay the message to client 1/2

## What the relay sees

the relay sees the public keys and the encrypted bytes.

## Files

- `relay.py` passes data between the two clients
- `client.py` the chat you type in
- `crypto.py` key exchange, encrypt, decrypt
- `prot.py` sends and receives full messages (length in front)
- `experiments/` small tests I did while learning

## How to run

```
pip install cryptography
```

Open 3 terminals in the project folder:

```
python relay.py
python client.py
python client.py
```

Type in one client, it shows up in the other.

## Limitations
- The security exists only if the codes in clients match.
- Same key for the whole chat. No Double Ratchet yet.
- The relay can see how long each message is.
- Only 2 people and only localhost for now.
- Written by a beginner while learning.
- Not audited

## Roadmap

- [x] Encrypted chat (X25519 + HKDF + ChaCha20-Poly1305)
- [x] Catch tampered messages
- [x] Message framing
- [ ] Handle disconnects
- [x] Safety number (stop MITM)
- [ ] Double Ratchet
- [ ] Panic button
- [ ] Relay as a Tor onion service
- [ ] GUI
