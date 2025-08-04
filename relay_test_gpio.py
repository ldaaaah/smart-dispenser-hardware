import RPi.GPIO as GPIO
import time

RELAY_PIN = 17  # GPIO17번 핀 (물리 11번)

GPIO.setmode(GPIO.BCM)
GPIO.setup(RELAY_PIN, GPIO.OUT)

print("릴레이 ON")
GPIO.output(RELAY_PIN, GPIO.LOW)  # 릴레이 ON
time.sleep(3)

print("릴레이 OFF")
GPIO.output(RELAY_PIN, GPIO.HIGH)  # 릴레이 OFF

GPIO.cleanup()
