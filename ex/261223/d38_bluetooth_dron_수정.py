import bluetooth, time
from machine import Pin, PWM, Timer

#블루투스 셋팅
NAME = "CAM-DW201-김나예"                                                        
UART = bluetooth.UUID("6E400001-B5A3-F393-E0A9-E50E24DCCA9E")
TX = (bluetooth.UUID("6E400003-B5A3-F393-E0A9-E50E24DCCA9E"), bluetooth.FLAG_NOTIFY)
RX = (bluetooth.UUID("6E400002-B5A3-F393-E0A9-E50E24DCCA9E"),
      bluetooth.FLAG_WRITE | bluetooth.FLAG_WRITE_NO_RESPONSE)
SERVICE = (UART, (TX, RX))

ble = bluetooth.BLE()
ble.active(True)
((tx_handle, rx_handle),) = ble.gatts_register_services((SERVICE,))

conn = None  
command = ""   
flag_10ms = False
isr_cnt = 0

#모터 셋팅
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
    # 원래: time.sleep(3) <- 이 한 줄 때문에 명령을 3초 동안 못 받아서 지움.

def make_payload(name):
    n = name.encode() 
    return bytes([2, 0x01, 0x06]) + bytes([len(n) + 1, 0x09]) + n

def advertise():
    ble.gap_advertise(100_000, adv_data=make_payload(NAME))

def ble_irq(event, data):
    global conn, command
    if event == 1:                              
        conn = data[0]
        print("연결됨")
    elif event == 2:                            
        conn = None
        print("끊김 → 다시 이름 알리기")
        advertise()
    elif event == 3:                       
        command = ble.gatts_read(rx_handle).decode().strip()
        
def speed_set():
    # 원래 : global btn_last, command (btn_last 는 쓰이지 않아 뺌)
    global command
    if command:
        text = command
        command = ""    # 원래 이 줄은 맨 아래에 있었다. 먼저 비워 둬야 아래 return 에도 안전하다.
        # 원래 : if command == "100":
        #           duty_set(100)
        #        elif command == "0":
        #           duty_set(0)
        #        else:
        #           send("모르는 명령")
        # 원래 : send("속도: " + str(int(command)) + "%")
        # 숫자가 아니면 int(command) 에서 ValueError 로 멈췄고, "속도: N%" 는 실제 듀티와 달랐다.
        try:
            value = int(text) # 숫자로 바꾸기 전에 확인한다
        except ValueError:
            send("숫자가 아닙니다:" + text + "(0~200 정수를 보내주세요)")
            return
        # 원래 : 0 ~ 200 범위 확인이 없었다.
        if value < 0:
            value = 0
        if value > 200:
            value = 200
        duty_set(value)
        send("받은 값" + text + " / 듀티 " + str(value) + " (0 ~ 200)")
        # 받은 값과 실제 듀티를 따로 보여 준다. 예: 250 -> "받은 값 250 / 듀티 200"

ble.irq(ble_irq)

def send(msg):
    print(msg)
    if conn is not None: 
        ble.gatts_notify(conn, tx_handle, msg.encode())


def timer_isr(t):
    global isr_cnt, flag_10ms 
    isr_cnt += 1
    if isr_cnt % 10 == 0:
        flag_10ms = True
    if isr_cnt >= 1000:
        isr_cnt = 0 


def task_10ms():
    speed_set()
        
tmr = Timer(0) 
tmr.init(period=1, mode=Timer.PERIODIC, callback=timer_isr)
advertise()
print("이름 알리는 중:", NAME)

try:
    while True:
        if flag_10ms:
            flag_10ms = False
            task_10ms()
except KeyboardInterrupt: 
    pass
finally:
    # 원래: tmr.deinit() -> M1~M4.deinit() -> duty_set(0)
    # 해제한 PWM 에 duty를 쓰면서 오류가 났따. 지금은 모터부터 0으로 두고 정리한다.
    duty_set(0)
    tmr.deinit()
    M1_motor.deinit()
    M2_motor.deinit()
    M3_motor.deinit()
    M4_motor.deinit()
    ble.gap_adbertise(None)
    ble.active(False)
    print("정지")
    