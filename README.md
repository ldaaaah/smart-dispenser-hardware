# 🧂 Smart Dispenser

> **AI 기반 시각장애인을 위한 스마트 양념 디스펜서**

<p align="center">
  <img width="750" src="https://github.com/user-attachments/assets/3589be44-1e4f-440b-8103-794ef6323118">
</p>

---

# 📌 Project Overview

시각장애인은 양념의 종류를 구별하거나 필요한 양을 계량하는 데 어려움을 겪습니다.

Smart Dispenser는 이러한 문제를 해결하기 위해 **음성 인식(STT)**, **AI(OpenAI API)**, **IoT(Raspberry Pi)** 기술을 활용하여 사용자가 원하는 양념과 양을 음성으로 입력하면 자동으로 정량 배출하는 스마트 디스펜서입니다.

---

# ✨ Key Features

- 🎤 Google STT 기반 음성 명령 인식
- 🤖 OpenAI API를 활용한 레시피 분석
- 🧂 양념 자동 정량 배출
- ⚖️ Load Cell 기반 무게 측정
- 🔊 Google TTS 음성 안내
- 📱 모바일 앱 연동
- 📡 MQTT 기반 IoT 통신

---

# 🛠 Tech Stack

### Language
- Python

### AI
- OpenAI API
- Google STT
- Google TTS

### IoT
- Raspberry Pi 5
- MQTT
- GPIO
- Water Pump
- Load Cell
- HX711

### Tools
- Git
- GitHub
- Linux

---

# 👩‍💻 My Role

- ✅ 프로젝트 팀장
- ✅ 프로젝트 기획 및 일정 관리
- ✅ Raspberry Pi 기반 하드웨어 개발
- ✅ Python 제어 로직 구현
- ✅ MQTT 통신 설계
- ✅ 센서 및 펌프 제어
- ✅ 하드웨어 테스트 및 디버깅
- ✅ 발표 및 프로젝트 문서 작성

---

# 🏗 System Architecture

<p align="center">
  <img width="750" src="https://github.com/user-attachments/assets/1094997a-978f-4989-8b7e-82ebf36a354e">
</p>

---

# 📑 Project Design

## 🔄 Service Flow

<p align="center">
  <img width="450" src="https://github.com/user-attachments/assets/ecfeae21-a936-4a96-9dae-8e52c69d046e">
</p>

---

## 🔄 Flow Chart

<p align="center">
  <img width="350" src="https://github.com/user-attachments/assets/d16eb3fd-6804-46b2-b1aa-96a255825eff">
</p>

---

## 🗄 ERD

<p align="center">
  <img width="650" src="https://github.com/user-attachments/assets/7e9d3e7a-9f81-4159-9d62-d773294afe77">
</p>

---

# 🔧 Trouble Shooting

## ① 정량 배출 오차

### 문제

펌프의 동작 시간에 따라 양념 배출량이 일정하지 않아 정량 제어가 어려웠습니다.

### 해결

반복적인 실험을 통해 시간별 배출량을 직접 측정하고 보정값을 적용하여 오차를 최소화하였습니다.

### 결과

정량 배출 정확도를 향상시키고 보다 안정적인 제어가 가능하도록 개선하였습니다.

---

## ② MQTT 통신 안정화

### 문제

Raspberry Pi와 디바이스 간 MQTT 통신 과정에서 연결이 불안정한 문제가 발생하였습니다.

### 해결

로그를 분석하며 원인을 파악하고 반복적인 테스트를 통해 통신 구조를 개선하였습니다.

### 결과

안정적인 데이터 송수신 환경을 구축하여 서비스 신뢰성을 높일 수 있었습니다.

---

## ③ 새로운 기술 학습

### 문제

프로젝트 시작 당시 하드웨어 개발 경험이 부족했습니다.

### 해결

회로 원리와 데이터시트를 학습하고 AI를 활용하여 회로 설계와 코드 검증을 반복하며 문제를 해결했습니다.

### 결과

Raspberry Pi 기반 하드웨어 제어와 IoT 시스템을 직접 구현할 수 있는 역량을 갖추게 되었습니다.

---

# 🎬 Demo Video

▶ [https://youtu.be/LkmkFu7Xxvs](https://www.youtube.com/watch?v=c3B2TxRuZLQ)

---

# 💡 What I Learned

- 프로젝트 기획부터 개발, 테스트까지 전체 개발 프로세스를 경험하였습니다.
- 새로운 기술을 빠르게 학습하고 실제 프로젝트에 적용하는 역량을 키웠습니다.
- AI를 단순한 검색 도구가 아닌 학습과 문제 해결을 위한 개발 도구로 적극 활용하였습니다.
- 팀장으로서 일정 관리와 협업을 경험하며 책임감과 의사소통 능력을 향상시켰습니다.
