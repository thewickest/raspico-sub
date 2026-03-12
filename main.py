from machine import Pin
from ntptime import settime
import time
from network_wrapper import connect_internet, reconnect_internet, is_online
from mqtt import MQTTEnvelope

led = Pin("LED", Pin.OUT)

if __name__ == "__main__":
    connect_internet()
    settime()
    mqtt_service = MQTTEnvelope()
    mqtt_service.connect_broker()
    led.on()

    while True:
        try:
            if (not is_online()):
                raise OSError('Client is not connected')

            mqtt_service.check_msg()
            mqtt_service.manage_heart_beat()

        except OSError as e:
            print('Exception:', e)
            reconnect_internet()
            mqtt_service.reconnect_broker()
            
        time.sleep(1)
            