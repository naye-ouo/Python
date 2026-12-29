from machine import Pin, ADC
import time

cds_sensor = ADC(Pin(8))
cds_sensor.atten(ADC.ATTN_11DB)

max_cds = 0
high = 0
medium = 0
row = 0

LED_RED = Pin(21,Pin.OUT)
LED_GREEN = Pin(47,Pin.OUT)
LED_BLUE = Pin(48,Pin.OUT)

while True:
    cds_value = cds_sensor.read()
    
    if cds_value > max_cds:
        max_cds = cds_value
        high = (max_cds/3)*2
        medium = (max_cds/3)
        
    print("cds_value: ",cds_value)
    print("max_cds: ",max_cds)
    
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
    
    time.sleep(0.5)