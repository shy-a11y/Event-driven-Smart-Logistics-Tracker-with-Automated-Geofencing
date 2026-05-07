import paho.mqtt.client as mqtt
import requests
import json

# --- 설정 값 ---
MQTT_BROKER = "127.0.0.1"  # Phase 1에서 만든 통신소(MQTT) 주소
MQTT_TOPIC = "truck/location"  # 트럭들이 메시지를 보낼 채널 이름
OPENFAAS_URL = "http://127.0.0.1:8080/function/location-processor"

# --- 통신소에서 트럭 메시지를 받았을 때 실행될 행동 ---
def on_message(client, userdata, msg):
    payload = msg.payload.decode("utf-8")
    print(f"\n🚚 [통신소 수신 완료] 트럭 위치 데이터가 도착했습니다: {payload}")
    
    try:
        # 요원(OpenFaaS)에게 데이터 던져주기
        print("🏃‍♂️ 배달부: 요원에게 데이터를 전달합니다...")
        response = requests.post(
            OPENFAAS_URL, 
            data=payload, 
            headers={'Content-Type': 'application/json'}
        )
        
        # 요원의 계산 결과 출력하기
        print(f"👨‍💼 요원(OpenFaaS) 판별 결과: {response.text}")
        
    except Exception as e:
        print(f"❌ 요원 전달 실패: {e}")

# --- 배달부 세팅 및 가동 ---
client = mqtt.Client()
client.on_message = on_message

print("📡 배달부 가동 준비 완료... 통신소 연결 중...")
try:
    client.connect(MQTT_BROKER, 1883, 60)
    client.subscribe(MQTT_TOPIC)
    print(f"✅ 연결 성공! [{MQTT_TOPIC}] 채널을 24시간 감시합니다. (종료하려면 Ctrl+C)")
    client.loop_forever()
except ConnectionRefusedError:
    print("❌ 에러: 통신소(MQTT)에 연결할 수 없습니다. 모스키토(Mosquitto) 컨테이너가 켜져 있는지 확인해 주세요!")