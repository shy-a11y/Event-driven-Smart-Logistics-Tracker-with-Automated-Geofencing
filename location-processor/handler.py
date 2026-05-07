import json
import math

def get_distance(lat1, lon1, lat2, lon2):
    # 지구 구면 거리 계산 (하버사인 공식)
    R = 6371.0  # 지구 반지름 (km)
    d_lat = math.radians(lat2 - lat1)
    d_lon = math.radians(lon2 - lon1)
    
    a = math.sin(d_lat / 2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(d_lon / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    
    return R * c

def handle(event, context):
    try:
        # 1. 트럭이 보낸 데이터(JSON) 읽기
        body = json.loads(event.body.decode('utf-8'))
        truck_lat = float(body.get("latitude"))
        truck_lon = float(body.get("longitude"))
        
        # 2. 목적지(물류센터) 좌표 세팅 (예: 서울시청)
        dest_lat = 37.5665
        dest_lon = 126.9780
        
        # 3. 거리 계산 및 지오펜싱(5km 반경) 판별
        distance = get_distance(truck_lat, truck_lon, dest_lat, dest_lon)
        is_inside = distance <= 5.0
        
        # 4. 결과물 정리
        result = {
            "truck_location": {"lat": truck_lat, "lon": truck_lon},
            "distance_km": round(distance, 2),
            "is_inside_geofence": is_inside,
            "status": "도착 임박" if is_inside else "이동 중"
        }
        
        return {
            "statusCode": 200,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps(result, ensure_ascii=False)
        }
        
    except Exception as e:
        return {
            "statusCode": 400,
            "body": f"Error: 입력 데이터가 잘못되었습니다. ({str(e)})"
        }