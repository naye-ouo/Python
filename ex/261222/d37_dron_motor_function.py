from machine import Pin, PWM
import time

M1_motor = PWM(Pin(4), freq = 10000, duty = 0)
M2_motor = PWM(Pin(5), freq = 10000, duty = 0)
M3_motor = PWM(Pin(40), freq = 10000, duty = 0)
M4_motor = PWM(Pin(41), freq = 10000, duty = 0)

duty_data = 0 #안정화를 위해 셋팅
#m1 = m2 = m3 = m4 = 0

def duty_set(duty_data):
    m1 = m2 = m3 = m4 = duty_data
    M1_motor.duty(m1)
    M2_motor.duty(m2)
    M3_motor.duty(m3)
    M4_motor.duty(m4)
    print(duty_data)
    time.sleep(3)

try:
    while True:
        duty_set(0)
        duty_set(100)
        time.sleep(1)
        
except KeyboardInterrupt:
    M1_motor.deinit()
    M2_motor.deinit()
    M3_motor.deinit()
    M4_motor.deinit()
    print("코드를 종료합니다.")