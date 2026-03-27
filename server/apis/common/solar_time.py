#!/usr/bin/env python3
"""
真太阳时API
根据出生地点经纬度计算真太阳时
"""

import math
from datetime import datetime, timedelta
from aiohttp import web

def calculate_true_solar_time(birth_time, longitude, timezone=8):
    """
    计算真太阳时
    birth_time: 出生时间 datetime对象
    longitude: 经度 (东经为正，西经为负)
    timezone: 标准时区 (默认北京时间8)
    """
    # 计算时区偏差（每度4分钟）
    timezone_offset = timezone * 15  # 度的偏移
    # 真太阳时与平太阳时之差（经度修正）
    longitude_offset = longitude * 4  # 每度4分钟
    
    # 计算真太阳时
    true_solar_minutes = (birth_time.hour * 60 + birth_time.minute) + (longitude - timezone_offset) * 4
    
    # 转换为小时和分钟
    true_hour = int(true_solar_minutes // 60)
    true_minute = int(true_solar_minutes % 60)
    
    # 处理超过24小时的情况
    if true_hour >= 24:
        true_hour -= 24
    elif true_hour < 0:
        true_hour += 24
    
    return true_hour, true_minute

def get_zodiac_hour(time_hour):
    """
    获取时辰（十二时辰）
    子时 23:00-01:00
    丑时 01:00-03:00
    寅时 03:00-05:00
    卯时 05:00-07:00
    辰时 07:00-09:00
    巳时 09:00-11:00
    午时 11:00-13:00
    未时 13:00-15:00
    申时 15:00-17:00
    酉时 17:00-19:00
    戌时 19:00-21:00
    亥时 21:00-23:00
    """
    if 23 <= time_hour or time_hour < 1:
        return "子时"
    elif 1 <= time_hour < 3:
        return "丑时"
    elif 3 <= time_hour < 5:
        return "寅时"
    elif 5 <= time_hour < 7:
        return "卯时"
    elif 7 <= time_hour < 9:
        return "辰时"
    elif 9 <= time_hour < 11:
        return "巳时"
    elif 11 <= time_hour < 13:
        return "午时"
    elif 13 <= time_hour < 15:
        return "未时"
    elif 15 <= time_hour < 17:
        return "申时"
    elif 17 <= time_hour < 19:
        return "酉时"
    elif 19 <= time_hour < 21:
        return "戌时"
    else:
        return "亥时"

def get_shichen_from_hour(hour):
    """根据小时获取时辰（含早子时/晚子时）"""
    if 23 <= hour or hour < 1:
        return "子时（晚子时）"
    elif 1 <= hour < 3:
        return "丑时"
    elif 3 <= hour < 5:
        return "寅时"
    elif 5 <= hour < 7:
        return "卯时"
    elif 7 <= hour < 9:
        return "辰时"
    elif 9 <= hour < 11:
        return "巳时"
    elif 11 <= hour < 13:
        return "午时"
    elif 13 <= hour < 15:
        return "未时"
    elif 15 <= hour < 17:
        return "申时"
    elif 17 <= hour < 19:
        return "酉时"
    elif 19 <= hour < 21:
        return "戌时"
    elif 21 <= hour < 23:
        return "亥时"
    elif hour == 1:
        return "丑时"
    return "子时"

async def handle_true_solar(request):
    """真太阳时API - 必须传入经度"""
    try:
        # 获取参数 - 经度必须
        longitude = request.query.get("lng")
        if not longitude:
            return web.json_response({"success": False, "error": "必须传入经度(lng)参数"}, status=400)
        
        longitude = float(longitude)
        
        year = int(request.query.get("year", datetime.now().year))
        month = int(request.query.get("month", datetime.now().month))
        day = int(request.query.get("day", datetime.now().day))
        hour = int(request.query.get("hour", datetime.now().hour))
        minute = int(request.query.get("minute", 0))
        timezone = float(request.query.get("tz", 8))  # 时区，默认北京时间
        
        # 创建出生时间
        birth_time = datetime(year, month, day, hour, minute)
        
        # 计算真太阳时
        true_hour, true_minute = calculate_true_solar_time(birth_time, longitude, timezone)
        
        # 获取时辰
        zodiac_hour = get_shichen_from_hour(true_hour)
        
        # 计算与地方时的差值
        offset_minutes = (longitude - timezone * 15) * 4
        
        result = {
            "input": {
                "birth_time": f"{year}-{month:02d}-{day:02d} {hour:02d}:{minute:02d}",
                "longitude": longitude,
                "timezone": timezone
            },
            "mean_solar_time": f"{hour:02d}:{minute:02d}",  # 地方平时
            "true_solar_time": f"{true_hour:02d}:{true_minute:02d}",  # 真太阳时
            "zodiac_hour": zodiac_hour,  # 时辰
            "offset_minutes": round(offset_minutes, 2),  # 偏差分钟数
            "offset_description": f"{'快' if offset_minutes > 0 else '慢'}{abs(round(offset_minutes, 0)):.0f}分钟"
        }
        
        return web.json_response({"success": True, "data": result})
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=400)
