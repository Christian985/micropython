import time
import wifi
import mqtt # O mqtt não salva informações

SSID = "mqtt"
SENHA = "12345678"

# BROKER = "test.mosquitto.org" - usa pra teste
BROKER = "192.168.137.1"
TOPICO = b"ce237/christian" # Determina aonde a informação fica armazenada

wifi.conectar_wifi(SSID, SENHA)
mqtt.conectar_mqtt(BROKER, "esp32_christian", TOPICO) # O nome precisa ser único

while True:
    try:
            dados = {"teste": "Corta as unhas Julia, pelo amor de Deus"} # sensor.ler_dht()
            if dados:
                    mqtt.publicar(TOPICO, dados)
            time.sleep(5)
    except Exception as err:
            print(f"Erro: {e}")
            time.sleep(10)