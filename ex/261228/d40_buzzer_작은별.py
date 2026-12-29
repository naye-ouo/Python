from machine import Pin, PWM
import time

melody_buzzer = PWM(Pin(6, Pin.OUT), freq = 100, duty = 0)
melody_buzzer.duty(0)

kang = 15
yak = 7

frequency_list = [
    261,261,392,392,440,440,392,
    349,349,329,329,293,293,261,
    392,392,349,349,329,329,293,
    392,392,349,349,329,329,293,
    261,261,392,392,440,440,392,
    349,349,329,329,293,293,261
]


duration_list = [
    500,500,500,500,500,500,1000,
    500,500,500,500,500,500,1000,
    500,500,500,500,500,500,1000,
    500,500,500,500,500,500,1000,
    500,500,500,500,500,500,1000,
    500,500,500,500,500,500,1000
]

beat_list = [
    kang, yak, kang, yak, kang, kang, kang,
    kang, yak, yak, yak, kang, kang, yak,
    yak, kang, yak, yak, kang, kang, yak,
    kang, yak, kang, yak, kang, kang, kang,
    kang, yak, yak, yak, kang, kang, yak,
    yak, kang, yak, yak, kang, kang, yak
]

try:
    while True:
        for i in range(len(frequency_list)):
            melody_buzzer.duty(beat_list[i])
            melody_buzzer.freq(frequency_list[i])
            time.sleep_ms(duration_list[i])
            melody_buzzer.duty(0)
            time.sleep_ms(50)
except:
    melody_buzzer.duty(0)