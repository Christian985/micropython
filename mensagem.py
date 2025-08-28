import time, network, espnow

sta = network.WLAN(network.STA_IF)
sta.active(True)

try:
    sta.config(channel=6)
except Exception:
    pass

e = espnow.ESPNow()

try:
    e.active(True)
except AttributeError:
    e.init()
    
RECEPTOR = b'\x94\xb9\x7e\xc0\x1b\x20'

e.add_peer(RECEPTOR)

while True:
    msgem = 'Christian e Leonardo'
    host, msg = e.recv()
    host_ = ':' .join('%02x' % b for b in host)
    e.send(RECEPTOR, msgem)
    time.sleep(1)
    print('enviando:', msgem, RECEPTOR)