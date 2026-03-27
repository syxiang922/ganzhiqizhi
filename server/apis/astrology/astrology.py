#!/usr/bin/env python3
"""
占星API - 基于kerykeion
"""

import os
from aiohttp import web

os.environ['KERYKEION_GEONAMES_USERNAME'] = 'demo'

from kerykeion import AstrologicalSubject

def analyze_astrology(name, year, month, day, hour, minute, lat, lng, tz_str):
    """分析星盘"""
    subject = AstrologicalSubject(
        name=name,
        year=year,
        month=month,
        day=day,
        hour=hour,
        minute=minute,
        city='',
        nation='',
        lat=lat,
        lng=lng,
        tz_str=tz_str
    )
    
    # 获取主要行星
    planets = {
        "sun": subject.sun.sign if subject.sun else "",
        "moon": subject.moon.sign if subject.moon else "",
        "mercury": subject.mercury.sign if subject.mercury else "",
        "venus": subject.venus.sign if subject.venus else "",
        "mars": subject.mars.sign if subject.mars else "",
        "jupiter": subject.jupiter.sign if subject.jupiter else "",
        "saturn": subject.saturn.sign if subject.saturn else "",
        "uranus": subject.uranus.sign if subject.uranus else "",
        "neptune": subject.neptune.sign if subject.neptune else "",
        "pluto": subject.pluto.sign if subject.pluto else ""
    }
    
    # 获取上升星座
    ascendant = subject.ascendant.sign if subject.ascendant else ""
    
    # 获取中天
    mc = ""
    if hasattr(subject, 'mc') and subject.mc:
        mc = subject.mc.sign
    
    return {
        "name": name,
        "birth": f"{year}-{month:02d}-{day:02d} {hour:02d}:{minute:02d}",
        "location": {"lat": lat, "lng": lng, "timezone": tz_str},
        "ascendant": ascendant,
        "midheaven": mc,
        "planets": planets
    }

async def handle_astrology(request):
    """占星API"""
    try:
        name = request.query.get("name", "测试")
        year = int(request.query.get("year", 1994))
        month = int(request.query.get("month", 9))
        day = int(request.query.get("day", 22))
        hour = int(request.query.get("hour", 10))
        minute = int(request.query.get("minute", 0))
        lat = float(request.query.get("lat", 40.7128))
        lng = float(request.query.get("lng", -74.0060))
        tz_str = request.query.get("tz", "Asia/Shanghai")
        
        result = analyze_astrology(name, year, month, day, hour, minute, lat, lng, tz_str)
        return web.json_response({"success": True, "data": result})
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=400)
