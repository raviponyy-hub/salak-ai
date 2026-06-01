from google import genai
from google.genai import types
from PIL import Image
import json
import io

import os
client = genai.Client(api_key=os.environ.get("AQ.Ab8RN6LPSNEw6AhvnL34Nfw_amx4TrqIOf08Dnh6EcgrSZyx4g"))

def analyze_salak_flower(image_bytes: bytes, temperature: float = None, humidity: float = None):
    img = Image.open(io.BytesIO(image_bytes))
    
    sensor_info = ""
    if temperature and humidity:
        sensor_info = f"อุณหภูมิ: {temperature}°C, ความชื้น: {humidity}%"

    prompt = f"""
    คุณเป็นผู้เชี่ยวชาญด้านการผสมเกสรสละ
    วิเคราะห์รูปดอกสละนี้และตอบเป็น JSON เท่านั้น ห้ามมีข้อความอื่น
    {f"ข้อมูล sensor: {sensor_info}" if sensor_info else ""}

    ตอบในรูปแบบนี้เท่านั้น:
    {{
        "is_ready": true หรือ false,
        "confidence": ตัวเลข 0-100,
        "status": "พร้อมผสมเกสร" หรือ "ยังไม่พร้อม",
        "reason": "เหตุผลสั้นๆ",
        "recommendation": "คำแนะนำสำหรับเกษตรกร"
    }}
    """

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=[prompt, img]
    )
    
    text = response.text.strip().replace("```json", "").replace("```", "").strip()
    return json.loads(text)