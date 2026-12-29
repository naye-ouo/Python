from machine import Pin, ADC, Timer
import time

cds_sensor = ADC(Pin(8))
cds_sensor.atten(ADC.ATTN_11DB)

max_cds = 0
high = 0
medium = 0
current = 0

LED_RED = Pin(21,Pin.OUT)
LED_GREEN = Pin(47,Pin.OUT)
LED_BLUE = Pin(48,Pin.OUT)

while True:
    cds_value = cds_sensor.read()
    
    if cds_value > max_cds:
        pending_timer = 0
        max_cds = cds_value
        high = (max_cds/3)*2
        medium = (max_cds/3)
        
    print("최대 밝기: ",max_cds)
    print("현재 밝기: ",cds_value)
    
    if cds_value > high :
        LED_RED.off()
        LED_GREEN.off()
        LED_BLUE.on()
        
    elif cds_value > medium :
        LED_RED.off()
        LED_GREEN.on()
        LED_BLUE.off()
        
    else :
        LED_RED.on()
        LED_GREEN.off()
        LED_BLUE.off()
    
    time.sleep(1)
    
    if max_cds > cds_value:
        pending_timer += 1
        if pending_timer > 10:
            current = cds_value
            max_cds = current
            pending_timer = 0
        
    