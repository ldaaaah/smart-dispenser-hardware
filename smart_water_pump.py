import RPi.GPIO as GPIO
import time

# 릴레이 GPIO 핀 번호
relay_pump1 = 17  # 간장 펌프
relay_pump2 = 27  # 알룰로스 펌프

# GPIO 초기화
GPIO.setmode(GPIO.BCM)
GPIO.setup(relay_pump1, GPIO.OUT)
GPIO.setup(relay_pump2, GPIO.OUT)
GPIO.output(relay_pump1, GPIO.HIGH)  # 기본 OFF
GPIO.output(relay_pump2, GPIO.HIGH)  # 기본 OFF

# 펌프 제어 함수
def test_pump(pin, duration, name):
    print(f"{name} 펌프 {duration}초 작동")
    GPIO.output(pin, GPIO.LOW)  # 펌프 ON
    time.sleep(duration)
    GPIO.output(pin, GPIO.HIGH)  # 펌프 OFF
    print(f"{name} 펌프 정지")

try:
    while True:
        choice = input("\n어떤 펌프 테스트? (1: 간장, 2: 알룰로스, q: 종료): ")

        if choice == "1":
            duration = float(input("작동 시간(초): "))
            test_pump(relay_pump1, duration, "간장")
        elif choice == "2":
            duration = float(input("작동 시간(초): "))
            test_pump(relay_pump2, duration, "알룰로스")
        elif choice == "q":
            print("테스트 종료")
            break
        else:
            print("잘못 입력. 다시 선택하세요.")

finally:
    GPIO.cleanup()
    print("GPIO 정리 완료")

