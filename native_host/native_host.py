#!/usr/bin/env python3
import sys, json, struct

def send_to_chrome(msg):
    data = json.dumps(msg).encode('utf-8')
    sys.stdout.buffer.write(struct.pack('I', len(data)) + data)
    sys.stdout.buffer.flush()

def read_from_python():
    raw = sys.stdin.buffer.read(4)
    if not raw:
        return None
    size = struct.unpack('I', raw)[0]
    return json.loads(sys.stdin.buffer.read(size).decode('utf-8'))

def main():
    while True:
        msg = read_from_python()
        if msg is None:
            break
        # Отправляем в расширение Chrome
        send_to_chrome(msg)
        
        # Ждём ответ от расширения и пересылаем обратно в Python
        resp = read_from_python()
        if resp:
            send_to_chrome(resp)

if __name__ == '__main__':
    main()
