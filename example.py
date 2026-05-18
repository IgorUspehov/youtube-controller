#!/usr/bin/env python3
"""Пример клиента для YouTube Controller Extension"""
import subprocess
import json
import struct

def send_msg(proc, msg):
    data = json.dumps(msg).encode()
    proc.stdin.write(struct.pack('I', len(data)) + data)
    proc.stdin.flush()

def recv_msg(proc):
    raw = proc.stdout.read(4)
    if not raw:
        return None
    size = struct.unpack('I', raw)[0]
    return json.loads(proc.stdout.read(size).decode())

# Запуск native host
proc = subprocess.Popen(
    ['python3', 'native_host/native_host.py'],
    stdin=subprocess.PIPE, stdout=subprocess.PIPE
)

# Создать вкладку
send_msg(proc, {'action': 'create_tab', 'url': 'https://youtube.com', 'sessionId': 1})
resp = recv_msg(proc)
print(resp)
