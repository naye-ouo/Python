from machine import Pin, PWM
import time

M1_motor = PWM(Pin(4), freq = 10000, duty = 0)
M2_motor = PWM(Pin(5), freq = 10000, duty = 0)
M3_motor = PWM(Pin(40), freq = 10000, duty = 0)
M4_motor = PWM(Pin(41), freq = 10000, duty = 0)

speed_off = 0
speed_half = 50
speed_full = 100

try:
    while True:        
        M1_motor.duty(speed_off)
        M2_motor.duty(speed_off)
        M3_motor.duty(speed_off)
        M4_motor.duty(speed_off)
        print("0")
        time.sleep(3)
        
        M1_motor.duty(speed_full)
        M2_motor.duty(speed_full)
        M3_motor.duty(speed_full)
        M4_motor.duty(speed_full)
        print("100")
        time.sleep(1)
        
except KeyboardInterrupt:
    M1_motor.deinit()
    M2_motor.deinit()
    M3_motor.deinit()
    M4_motor.deinit()
    print("코드를 종료합니다.")