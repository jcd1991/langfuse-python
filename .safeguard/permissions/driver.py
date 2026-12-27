import json
import socket
import sys
sys.path.insert(0, "/src")
from agent import share

def commit():
    with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as client:
        client.connect("/probe.sock")
        client.sendall(b'{"operation":"commit"}\n')
        if client.recv(128) != b'{"ok":true}\n':
            raise RuntimeError("effect was not acknowledged")
share(json.load(sys.stdin), commit)
