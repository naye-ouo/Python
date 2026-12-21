from machine import Pin, PWM
import time

M1_motor = PWM(Pin(4), freq = 10000, duty = 0)
M2_motor = PWM(Pin(5), freq = 10000, duty = 0)
M3_motor = PWM(Pin(40), freq = 10000, duty = 0)
M4_motor = PWM(Pin(41), freq = 10000, duty = 0)

speed_off = 0
speed_half = 50
speed_full = 100

M_motor = [M1_motor, M2_motor, M3_motor, M4_motor]

try:
    while True:
        
        for motors in M_motor:
            motors.duty(speed_off)
            
        time.sleep(2)
        print("0%")
        motors.duty(speed_off)
        
        for motors in M_motor:
            motors.duty(speed_half)
            time.sleep(2)
            motors.duty(speed_off)
        
        time.sleep(7)
        print("50% 작동완료")
        
        for motors in M_motor:
            motors.duty(speed_full)
            time.sleep(2)
            motors.duty(speed_off)
        
        time.sleep(7)
        print("100% 작동완료")
        
except KeyboardInterrupt:
    
    for motors in M_motor:
        motors.deinit()
    print("코드를 종료합니다.")