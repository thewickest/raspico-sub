from machine import Pin, PWM
from time import sleep

servo = PWM(Pin(0))
servo.freq(50)
## Sets the angle of the servo motor connected to the Raspberry Pico
def set_angle(degree):
    min_duty = 1638
    max_duty = 7864
    duty = int(min_duty + (max_duty - min_duty) * degree / 180)
    servo.duty_u16(duty)

## Moves a servo
def click_switch():
    set_angle(-10)
    sleep(0.5)
    set_angle(30)