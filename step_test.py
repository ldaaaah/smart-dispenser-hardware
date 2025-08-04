import RPi.GPIO as GPIO
import time

# ✅ 현재 연결된 핀 (BCM 번호)
motor_pins = [22, 23, 24, 25]  # IN1, IN2, IN3, IN4 순서

# ✅ 스텝 시퀀스 (8단계 하프스텝)
seq = [
    [1,0,0,1],
    [1,0,0,0],
    [1,1,0,0],
    [0,1,0,0],
    [0,1,1,0],
    [0,0,1,0],
    [0,0,1,1],
    [0,0,0,1]
]

# ✅ GPIO 설정
GPIO.setmode(GPIO.BCM)
for pin in motor_pins:
    GPIO.setup(pin, GPIO.OUT)
    GPIO.output(pin, 0)

def step_motor(steps, delay=0.005):
    """스텝모터 회전 함수"""
    for _ in range(steps):
        for pattern in seq:
            for pin, val in zip(motor_pins, pattern):
                GPIO.output(pin, val)
            time.sleep(delay)

try:
    print("✅ 스텝모터 정방향 1회전")
    step_motor(512)   # 약 1회전 (28BYJ-48 기준)

    print("✅ 스텝모터 역방향 1회전")
    for _ in range(512):
        for pattern in reversed(seq):
            for pin, val in zip(motor_pins, pattern):
                GPIO.output(pin, val)
            time.sleep(0.005)

finally:
    GPIO.cleanup()
    print("✅ GPIO 클린업 완료")



