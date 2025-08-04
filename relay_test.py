import RPi.GPIO as GPIO
import time

relay_pin = 17  # 릴레이 제어 GPIO 핀

GPIO.setmode(GPIO.BCM)
GPIO.setup(relay_pin, GPIO.OUT)

try:
    # 릴레이 ON (펌프 켜짐)
    GPIO.output(relay_pin, GPIO.LOW)  # LOW가 ON인 모듈
    print("펌프 작동 시작")
    time.sleep(2)  # 🕒 2초 동안 펌프 작동

    # 릴레이 OFF (펌프 꺼짐)
    GPIO.output(relay_pin, GPIO.HIGH)
    print("펌프 작동 종료")

finally:
    GPIO.cleanup()


