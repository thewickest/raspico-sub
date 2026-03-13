from machine import unique_id
import ssl
import ubinascii
from time import time
from umqtt.robust import MQTTClient

import config
from servo import click_switch
from files import read_pem
from led import led_toggle

class MQTTEnvelope:
    MQTT_CLIENT_KEY = config.KEY_NAME
    MQTT_CLIENT_CERT = config.CERT_NAME
    MQTT_CLIENT_ID = ubinascii.hexlify(unique_id())
    MQTT_BROKER = config.BROKER
    MQTT_BROKER_CA = config.BROKER_CA
    KEEP_ALIVE = 120
    key = read_pem(MQTT_CLIENT_KEY)
    cert = read_pem(MQTT_CLIENT_CERT)
    ca = read_pem(MQTT_BROKER_CA)
    last_ping = time()

    def __init__(self):
        self.client = MQTTClient(
            self.MQTT_CLIENT_ID,
            self.MQTT_BROKER,
            keepalive=self.KEEP_ALIVE,
            ssl=True,
            ssl_params={
                "key": self.key,
                "cert": self.cert,
                "server_hostname": self.MQTT_BROKER,
                "cert_reqs": ssl.CERT_REQUIRED,
                "cadata": self.ca
            }
        )

    def on_mqtt_msg(self,topic, msg):
        topic_str = topic.decode()
        msg_str = msg.decode()

        if topic_str.strip() is config.TOPIC_NAME:
            print(f'TOPIC: {topic_str} - {msg_str}')
            if msg_str.strip() is config.MESSAGE_NAME:
                click_switch()
            elif msg_str.strip() is 'LED':
                led_toggle()

    def connect_broker(self, clean_session= True, timeout=None):
        try:
            print(f"Connecting to MQTT Broker")

            self.client.set_callback(self.on_mqtt_msg)
            self.client.connect(clean_session, timeout)
            self.client.subscribe(config.TOPIC_NAME)

            print("Connection stablished, awaiting messages")
        except Exception as e:
            print('There was an error in the MQTT Connection')
            print('Exception:', e)

    def reconnect_broker(self):
        i = 0
        try_number = 1
        while 1:
            try:
                print(f'Reconnecting to MQTT Broker...{try_number}')
                return self.connect_broker(False, 60)
            except OSError as e:
                self.client.log(True, e)
                i += 1
                self.client.delay(i)

    def check_msg(self):
        self.client.check_msg()

    def ping(self):
        self.client.ping()

    def subscribe(self):
        self.client.subscribe(config.TOPIC_NAME)

    def manage_heart_beat(self):
        if(time() - self.last_ping > self.KEEP_ALIVE):
            self.client.ping()
            self.last_ping = time()