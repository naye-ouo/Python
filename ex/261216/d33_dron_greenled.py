

from machine import Pin
import time

led = Pin(42, Pin.OUT)

try:
    while True:
        led.value(1)
        print("LED 켬")
        time.sleep(0.5)
        led.value(0)
        print("LED 끔")
        time.sleep(0.5)
        
except KeyboardInterrupt:
    led.value(0)
    print("코드를 종료합니다")