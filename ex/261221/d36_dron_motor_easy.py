from machine import Pin, PWM
import time

M1_motor = PWM(Pin(4), freq = 10000, duty = 0)
M2_motor = PWM(Pin(5), freq = 10000, duty = 0)
M3_motor = PWM(Pin(40), freq = 10000, duty = 0)
M4_motor = PWM(Pin(41), freq = 10000, duty = 0)

speed_off = 0
speed_half = 50
speed_full = 100

M_motors = [M1_motor, M2_motor, M3_motor, M4_motor]

try:
    while True:
        M1_motor.duty(speed_off)
        print("50")
        time.sleep(2)
        
        M1_motor.duty(speed_half)
        M2_motor.duty(speed_half)
        print("50")
        time.sleep(2)
        
        M1_motor.duty(speed_half)
        M2_motor.duty(speed_half)
        M3_motor.duty(speed_half)

        print("50")
        time.sleep(2)
        
        M1_motor.duty(speed_half)
        M2_motor.duty(speed_half)
        M3_motor.duty(speed_half)
        M4_motor.duty(speed_half)

        print("50")
        time.sleep(2)
        
except KeyboardInturrupt:
    M1_motor.deinit()
    M2_motor.deinit()
    M3_motor.deinit()
    M4_motor.deinit()
    print("코드를 종료합니다.")

알았어 그러면 내가 이거 수정해볼게 쉿 조용