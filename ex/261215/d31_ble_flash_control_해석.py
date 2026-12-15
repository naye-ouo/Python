import bluetooth, time
from machine import Pin, PWM, Timer

NAME = "CAM-DW201-김나예" #블루투스 기기 이름                        
btn = Pin(0, Pin.IN, Pin.PULL_UP) #보드 버튼 설정값            
flash = PWM(Pin(4), freq=1000, duty=0) #밝기 조절이 가능한 플래시 설정값         
red = Pin(33, Pin.OUT, value=1) #빨간색 LED 설정값                
BRIGHT = 60 #미리 정해 놓은 duty 값                                    

#UART = 통로를 만드는 거 (TX/RX 로 구분) #TX 보드 -> 폰 #RX 폰 -> 보드
UART = bluetooth.UUID("6E400001-B5A3-F393-E0A9-E50E24DCCA9E")
#bluetooth.FLAG_NOTIFY = 스마트폰에 데이터를 알림으로 보낼 수 있도록 설정
TX = (bluetooth.UUID("6E400003-B5A3-F393-E0A9-E50E24DCCA9E"), bluetooth.FLAG_NOTIFY)
#FLAG_WRITE = 스마트폰이 보드에 데이터를 쓰도록 허용
#FLAG_WRITE_NO_RESPONSE = 스마트폰이 쓰기 완료 응답을 기다리지 않고 데이터를 쓰도록 허용
RX = (bluetooth.UUID("6E400002-B5A3-F393-E0A9-E50E24DCCA9E"),
      bluetooth.FLAG_WRITE | bluetooth.FLAG_WRITE_NO_RESPONSE)
#UART, TX, RX 하나의 서비스로 묶어주는 코드
SERVICE = (UART, (TX, RX))

#블루투스 활성화 하기 / False 전달 시 비활성화
ble = bluetooth.BLE()
ble.active(True)
((tx_handle, rx_handle),) = ble.gatts_register_services((SERVICE,)) #요소가 하나 뿐인 튜플

#전역 변수 초기화
conn = None  #현재 연결된 스마트폰의 연결 핸들
command = "" #스마트폰에서 받은 명령어    
btn_last = 1 #이전 버튼 상태
flag_10ms = False #10ms 가 지났는지 확인하는 깃발
isr_cnt = 0  #타이머 인터럽트 발생 횟수를 세는 변수

#스마트폰에서 보드를 검색할 수 있도록 광고 데이터를 만드는 함수
def make_payload(name):
    n = name.encode() #.encode -> 문자열을 바이트로 변환하는 메서드
    return bytes([2, 0x01, 0x06]) + bytes([len(n) + 1, 0x09]) + n

#스마트폰에서 보드를 검색할 수 있도록 주기적으로 자신의 존재를 알리는 함수
def advertise():
    ble.gap_advertise(100_000, adv_data=make_payload(NAME))
    #100_000 는 광고 주기 = 100000

#블루투스 이벤트 처리하기
#ble_irq 블루투스에서 특정 사건이 발생했을 때 실행되는 함수
def ble_irq(event, data): #event와 data 값도 블루투스가 전달함
    global conn, command
    if event == 1:                              
        conn = data[0] #연결 핸들
        print("연결됨")
    elif event == 2:                            
        conn = None
        print("끊김 → 다시 이름 알리기")
        advertise()
    elif event == 3: #이때 커맨트에 내가 작성한 데이터를 읽음                        
        command = ble.gatts_read(rx_handle).decode().strip()
        #.decode() 바이트를 문자열로 변환 / .strip() 문자열 앞뒤의 공백을 제거

ble.irq(ble_irq) #블루투스 객체에게 이벤트가 발생하면 ble_irq() 함수를 실행해줘!

#스마트폰으로 데이터 보내는 함수
def send(msg):
    print(msg)
    if conn is not None: #스마트폰이 연결되어 있는지 확인
        ble.gatts_notify(conn, tx_handle, msg.encode()) #스마트폰으로 데이터를 전송
        #누구한테, 어떤 통로로, 어떤 데이터를 보낼 것인지

#타이머 인터럽트 처리
def timer_isr(t):
    global isr_cnt, flag_10ms #전역 변수의 값을 수정할 수 있도록 함
    isr_cnt += 1 #인터럽트 발생 횟수를 1 증가시킴
    if isr_cnt % 10 == 0: #10ms가 지났는지 확인함
        flag_10ms = True  #10ms가 지났다고 표시함
    if isr_cnt >= 1000:   #1000ms가 지났는지 확인함
        isr_cnt = 0 #카운트를 초기화함

#10ms 마다 명령어 처리하기
def task_10ms():
    global btn_last, command
    if command: #빈 문자열이면 False, 내용이 있는 문자열이면 True
                #스마트폰으로부터 받은 명령어가 있는가? T/F                            
        if command == "1":
            flash.duty(BRIGHT)
            red.value(0)
            send("플래시 켜짐")
        elif command == "0":
            flash.duty(0)
            red.value(1)
            send("플래시 꺼짐")
        else:
            send("모르는 명령: " + command)
        flash.duty(int(command)) #int(command) 는 그냥 형변환만 함               
        send("밝기: " + str(int(command)/1023 * 100) + "%") 
        command = ""   #처리한 명령어 비우기                        

    #PULL_UP 0 : 눌림 / 1 : 뗌    
    now = btn.value() #현재 버튼의 상태를 담음
    if btn_last == 1 and now == 0: #btn_last 이전 버튼 상태            
        send("보드 버튼 눌림")
    btn_last = now

tmr = Timer(0) #0번 타이머 객체 생성
tmr.init(period=1, mode=Timer.PERIODIC, callback=timer_isr)
#실행 주기를 1ms로 설정하고 주기적으로 반복 실행하도록 설정하며, 타이머가 작동할 때 timer_isr 함수를 계속 실행함
advertise()#주기적으로 자신의 존재를 알림
print("이름 알리는 중:", NAME)#보드 이름 콘솔에 출력

try: #에외처리 문법 try : 실행할 코드
    while True:
        if flag_10ms:
            flag_10ms = False
            task_10ms()
except KeyboardInterrupt: #예외처리 문법 except : 예외가 발생했을 때 실행할 코드
    tmr.deinit()   #타이머 작동 중지
    flash.duty(0)  #플래시 LED 밝기를 0으로 설정
    flash.deinit() #PWM 기능 해제
    ble.gap_advertise(None) #블루투스 광고 중지
    ble.active(False) #블루투스 비활성화
    red.value(1) #빨간색 LED 끄기
    print("정지") #종료 메시지 출력

