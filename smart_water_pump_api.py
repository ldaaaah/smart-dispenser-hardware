from flask import Flask, request, jsonify
import RPi.GPIO as GPIO
import time

app = Flask(__name__)

# 릴레이 GPIO 핀 번호
relay_pump1 = 27  # 간장 펌프
relay_pump2 = 17  # 알룰로스 펌프

# GPIO 초기화
GPIO.setmode(GPIO.BCM)
GPIO.setup(relay_pump1, GPIO.OUT)
GPIO.setup(relay_pump2, GPIO.OUT)
GPIO.output(relay_pump1, GPIO.HIGH)  # 기본 OFF
GPIO.output(relay_pump2, GPIO.HIGH)  # 기본 OFF

# 펌프 제어 함수
def pump_on(pin, duration):
    GPIO.output(pin, GPIO.LOW)  # 릴레이 ON
    print(f"펌프 ON (GPIO {pin})")
    time.sleep(duration)
    GPIO.output(pin, GPIO.HIGH)  # 릴레이 OFF
    print(f"펌프 OFF (GPIO {pin})")

# REST API 엔드포인트
@app.route('/pump', methods=['POST'])
def control_pump():
    data = request.get_json()
    pump = data.get('pump')          # 'soy' 또는 'allulose'
    duration = data.get('duration')  # 작동 시간(초)

    if pump == "soy":
        pump_on(relay_pump1, duration)
        return jsonify({"status": "ok", "message": f"간장 펌프 {duration}초 작동"})
    elif pump == "allulose":
        pump_on(relay_pump2, duration)
        return jsonify({"status": "ok", "message": f"알룰로스 펌프 {duration}초 작동"})
    else:
        return jsonify({"status": "error", "message": "Invalid pump name"})

# 앱 실행
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)
