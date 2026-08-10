import requests

def get_weather(lat, lon):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {"latitude": lat, "longitude": lon, "current_weather": True}
    try:
        response = requests.get(url, params=params, timeout=5)
    except requests.exceptions.ConnectionError:
        print("连接失败，请稍后再试")
        return None
    except requests.exceptions.Timeout:
        print("响应时间过长，请稍后再试")
        return None
    else:
        data = response.json()
        weather = data["current_weather"]
        return weather

def weather_code_to_text(code):
    try:
        code = int(code)
        if code == 0: return "晴"
        elif code == 1: return "多云"
        elif code == 2 or code == 3: return "阴"
        elif code == 45: return "雾"
        elif code == 48: return "雾凇"
        elif code == 51: return "小毛毛雨"
        elif code == 53: return "中毛毛雨"
        elif code == 55: return "大毛毛雨"
        elif code == 61: return "小雨"
        elif code == 63: return "中雨"
        elif code == 65: return "大雨"
        elif code == 71: return "小雪"
        elif code == 73: return "中雪"
        elif code == 75: return "大雪"
        elif code == 80: return "小阵雨"
        elif code == 81: return "中阵雨"
        elif code == 82: return "大阵雨"
        elif code == 95: return "雷暴"
        elif code == 96: return "雷暴+冰雹"
        elif code == 99: return "雷暴大冰雹"
        else: return f"未知天气：{code}"
    except ValueError:
        return "代码只能为数字"

def weather_code_to_prompt(code):
    try:
        code = int(code)
        if code == 0 or code == 1:
            return "天气不错，适合出门游玩哦~☀️"
        elif code == 2 or code == 3:
            return "今天是阴天，看起来很阴沉呢"
        elif code == 45 or code == 48:
            return "今天有雾，开车出行要注意安全哦~"
        elif code == 61 or code == 63 or code == 65 or code == 80 or code == 81 or code == 82:
            return "今天下雨，要记得带伞！"
        elif code == 71 or code == 73 or code == 75:
            return "今天下雪了，出行要注意安全！"
        elif code == 95 or code == 96 or code == 99:
            return "今天会有冰雹！很危险！尽量呆在室内！"
        else:
            return f"未知天气:{code}"
    except ValueError:
        return "代码只能为数字"

def main():
    cities = {
        "北京": {"lat": 39.9, "lon": 116.4},
        "上海": {"lat": 31.2, "lon": 121.5},
        "广州": {"lat": 23.1, "lon": 113.3},
        "深圳": {"lat": 22.5, "lon": 114.1},
        "成都": {"lat": 30.6, "lon": 104.1},
        "三明": {"lat": 26.13, "lon": 117.6},
        "重庆": {"lat": 29.35, "lon": 106.33},
    }
    print("支持城市：", "、".join(cities.keys()))
    while True:
        try:
            city = input("\n请输入城市名（q退出）： ").strip()
            if city == "q":
                print("再见！")
                break
            if not city:
                print("城市不能为空！")
                continue
            if city not in cities:
                print("暂不支持该城市")
                continue
            info = cities[city]
            weather = get_weather(info["lat"], info["lon"])
            if weather is None:
                print("查询失败请检查网络")
                continue
            desc = weather_code_to_text(weather["weathercode"])
            prompt = weather_code_to_prompt(weather["weathercode"])
            print(f"\n{city} {weather['time']}")
            print(f"天气：{desc} 温度：{weather['temperature']}°C 风速：{weather['windspeed']} km/h")
            print(prompt)
        except Exception as e:
            print(f"出错了：{e}")

if __name__ == "__main__":
    main()
