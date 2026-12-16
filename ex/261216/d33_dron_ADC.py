from machine import Pin, ADC
import time

adc = ADC(Pin(2))

try:
    while True:
        raw = adc.read()
        voltage = raw / 4095 * 5.02 * 0.96
        percent = (voltage - 3.0) / (4.25 - 3.0) * 100
        print("raw", raw, "| 전압", round(voltage, 2),"V | 잔량", round(percent), "%")
        time.sleep(1.0)
        
except KeyboardInterrupt:
    print("코드를 종료합니다.")