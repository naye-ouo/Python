from machine import Pin, PWM
import time

DEBOUNCE_MS = 70

levels = [0, 0.1, 0.3, 0.6, 0.9]
index = 0
was_pressed = False
current = 0 #지금 실제로 보내는 밝기 값

led = Pin(4, Pin.OUT, value = 0)
pwm = PWM(led, freq=16000, duty=0)
button = Pin(0, Pin.IN, Pin.PULL_UP)

raw_last = button.value()
stable = 1 #인정된 버튼 값: 1=뗌, 0=눌림
#print(time.ticks_ms())
since = time.ticks_ms()
#print("since", since)

def debounce_control(now) -> int:
    global raw_last, stable, since
    raw = button.value()
    if raw != raw_last:
        raw_last = raw
        since = now
    elif time.ticks_diff(now, since) >= DEBOUNCE_MS:
        stable = raw
    
    return stable

def button_control() -> int:
    global was_pressed, index
    stable_value = debounce_control(time.ticks_ms())
    if stable_value == 0:
        if was_pressed == False:
            index = index + 1
            if index >= len(levels):
                index = 0
                
    if stable_value == 0:
        was_pressed = True
    else:
        was_pressed = False
    return index

def get_ratio(index) -> float:
    ratio = levels[index]
    return ratio

def duty_control(ratio) -> int:
    duty = int(ratio * 1023)
    return duty

def ramp_control(now, target) -> int:
    if now < target:
        now = now + 1
    elif now > target:
        now = now - 1
    return now
    
while True:
    target = duty_control(get_ratio(button_control()))
    current = ramp_control(current, target)
    pwm.duty(current)
    time.sleep_ms(1)