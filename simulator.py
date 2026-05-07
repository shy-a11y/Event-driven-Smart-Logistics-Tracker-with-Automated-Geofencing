import paho.mqtt.client as mqtt
import time
import json
import random

# 1. 우리가 만든 통신소(MQTT) 주소
BROKER_ADDRESS = "localhost"
PORT = 1883
TOPIC = "logistics/trucks/truck-001/location"

# 2. 통신소에 연결하기
client = mqtt.Client()
client.connect(BROKER_ADDRESS, PORT)

print("Virtual truck simulator began!")

# 3. 트럭의 초기 위치 (서울시청 근처)
lat = 37.5665
lng = 126.9780

# 4. 무한 반복하면서 위치 전송하기
while True:
    # 트럭이 움직이는 것처럼 위도, 경도를 아주 조금씩 바꿉니다
    lat += random.uniform(-0.0001, 0.0001)
    lng += random.uniform(-0.0001, 0.0001)

    # 보낼 데이터를 깔끔하게 묶어줍니다 (JSON 형식)
    data = {
        "truck_id": "truck-001",
        "lat": round(lat, 5),
        "lng": round(lng, 5),
        "timestamp": int(time.time())
    }

    # 데이터를 문자열로 포장해서 통신소(Topic)로 슝! 쏩니다
    payload = json.dumps(data)
    client.publish(TOPIC, payload)
    
    # 터미널 창에 내가 뭘 보냈는지 보여줍니다
    print(f"Location data transmitted successfully: {payload}")

    # 2초 쉬고 다시 반복!
    time.sleep(2)