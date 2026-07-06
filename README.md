# 🧂 Smart Dispenser

> AI 기반 시각장애인을 위한 스마트 양념 디스펜서

<p align="center">
<img src="메인사진" width="400">
</p>
<img width="1027" height="684" alt="디스펜서-앱" src="https://github.com/user-attachments/assets/3589be44-1e4f-440b-8103-794ef6323118" />


---
<img width="821" height="530" alt="구성도" src="https://github.com/user-attachments/assets/a1352b9e-bcff-49e8-8180-3d7eca293ecb" />

## 📌 프로젝트 소개

시각장애인이 양념의 종류를 구별하고 정량을 계량하는 어려움을 해결하기 위해
음성 인식과 IoT 기술을 활용한 스마트 양념 디스펜서를 개발하였습니다.

사용자가 음성으로 양념과 양을 입력하면
AI가 레시피를 분석하고 Raspberry Pi가 양념을 자동으로 정량 배출하는 시스템입니다.

---

## ✨ 주요 기능

- 🎤 음성 명령(STT)
- 🤖 AI 레시피 분석
- 🧂 자동 정량 배출
- ⚖️ 센서 기반 제어
- 🔊 음성 안내(TTS)
- 📱 앱 연동

---

## 🛠 Tech Stack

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

---

## 👩‍💻 담당 역할

- 프로젝트 팀장
- 프로젝트 기획 및 일정 관리
- Raspberry Pi 기반 하드웨어 개발
- Python 제어 로직 구현
- MQTT 통신 설계
- 센서 및 펌프 제어
- 하드웨어 테스트 및 디버깅

---

## 🏗 시스템 구조도

<img width="821" height="530" alt="구성도" src="https://github.com/user-attachments/assets/1094997a-978f-4989-8b7e-82ebf36a354e" />


---

## 📷 프로젝트 사진
플로우차트
<img width="673" height="1342" alt="플로우차트" src="https://github.com/user-attachments/assets/d16eb3fd-6804-46b2-b1aa-96a255825eff" />


엔티티 관계도
<img width="790" height="660" alt="엔티티관계도ERD" src="https://github.com/user-attachments/assets/7e9d3e7a-9f81-4159-9d62-d773294afe77" />

서비스 시나리오
<img width="447" height="347" alt="서비스시나리오" src="https://github.com/user-attachments/assets/ecfeae21-a936-4a96-9dae-8e52c69d046e" />


---

## 🔧 Trouble Shooting

### 1. 정량 배출 오차

펌프의 동작 시간에 따라 배출량 편차가 발생하였습니다.

→ 반복 실험을 통해 시간별 배출량을 측정하고 보정값을 적용하여 정량 배출 정확도를 향상시켰습니다.

---

### 2. MQTT 통신 안정화

Raspberry Pi와 디바이스 간 통신이 불안정한 문제가 발생했습니다.

→ 로그 분석과 반복 테스트를 통해 통신 구조를 개선하고 안정적인 데이터 송수신 환경을 구축했습니다.

---

### 3. 새로운 기술 습득

IoT 하드웨어 개발 경험이 부족했지만
데이터시트와 기술 문서를 학습하고 AI를 활용하여 회로와 제어 로직을 검증하며 문제를 해결했습니다.

---

## 🎥 Demo

https://유튜브<img width="1027" height="684" alt="디스펜서-앱" src="https://github.com/user-attachments/assets/614d9f67-5cf6-4b2f-9b08-cafcabb3a5a8" />
