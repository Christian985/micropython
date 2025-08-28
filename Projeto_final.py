# Importação das bibliotecas necessárias
from machine import Pin, ADC  # ADC para leitura de sinais analógicos, Pin para configuração de pinos
import time  # Biblioteca para atrasos no código
import network

wlan = network.WLAN(network.STA_IF)
wlan.active(True) # Ativa o wifi

mac_ = wlan.config('mac') # Recebe o mac do esp32
print(mac_)

mac_ = ':' .join('%02x' % b for b in mac_)
# print('oi')
print(mac_)

# pino analogico
ldr_a = ADC(Pin(35))
ldr_a.atten(ADC.ATTN_11DB)
ldr_a.width(ADC.WIDTH_12BIT)

led_teste = Pin(12, Pin.OUT)



while True:
    ldr_ = ldr_a.read()

    print(ldr_)
    led_teste.value(1)
    time.sleep(1)
