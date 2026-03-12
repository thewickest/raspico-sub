import network
from time import sleep
import config

SSID = config.SSID
PASS = config.PASS
MAX_DELAY = 60

sta_if = network.WLAN(network.STA_IF)

def connect_internet():
    try:
        print("Connecting to internet...")
        sta_if.config(pm = network.WLAN.PM_NONE)
        sta_if.active(True)
        sta_if.connect(SSID, PASS)

        for i in range(0, 10):
            if not sta_if.isconnected():
                sleep(1)
            else:
                print("Connected to Wi-Fi")
                break
        if not sta_if.isconnected():
            raise Exception('Unable to connect to WiFI')
    except Exception as e:
        print('There was an issue connecting to WIFI')

def reconnect_internet():
    incremental_delay = 10
    try_number = 1
    while True:
        print(f'Trying to reconnect...{try_number}')
        connect_internet()
        if(is_online()):
            return
        sleep(min(incremental_delay, MAX_DELAY))
        incremental_delay *= 2
        try_number+=1

def is_online():
    return sta_if and sta_if.isconnected()
