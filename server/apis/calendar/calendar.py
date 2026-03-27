#!/usr/bin/env python3
"""
万年历API模块 - 增强版
提供：农历干支+建除+星宿+星座+节气时间+流月+流日
"""

from datetime import datetime
from aiohttp import web
from lunar_python import Lunar, Solar
import calendar as cal

JIANCHU = ["建", "除", "满", "平", "定", "执", "破", "危", "成", "收", "开", "闭"]

XINGXIU = ["角", "亢", "氐", "房", "心", "尾", "箕", "斗", "牛", "女", "虚", "危", 
           "室", "壁", "奎", "娄", "胃", "昴", "毕", "觜", "参", "井", "鬼", "柳", 
           "星", "张", "翼", "轸"]

CONSTELLATION = [
    ("魔蝎座", 1, 20), ("水瓶座", 2, 19), ("双鱼座", 3, 20),
    ("白羊座", 4, 20), ("金牛座", 5, 21), ("双子座", 6, 21),
    ("巨蟹座", 7, 23), ("狮子座", 8, 23), ("处女座", 9, 23),
    ("天秤座", 10, 23), ("天蝎座", 11, 22), ("射手座", 12, 22)
]

TIANGAN = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"]
DIZHI = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]


def get_constellation(month, day):
    """获取星座"""
    for name, m, d in CONSTELLATION:
        if month < m or (month == m and day <= d):
            return name
    return CONSTELLATION[0][0]


def get_xingxiu(year, month, day):
    """获取二十八星宿"""
    base = datetime(1900, 1, 1)
    date = datetime(year, month, day)
    days = (date - base).days
    return XINGXIU[days % 28]


def get_jianchu(year, month, day):
    """获取建除"""
    base = datetime(1984, 1, 1)
    date = datetime(year, month, day)
    days = (date - base).days
    return JIANCHU[days % 12]


def get_day_ganzhi(year, month, day):
    """获取日干支 - 以1994-09-22(辛亥日)为基准"""
    base_date = datetime(1994, 9, 22)
    base_gan = 7  # 辛
    base_zhi = 11  # 亥
    date = datetime(year, month, day)
    days = (date - base_date).days
    gan_idx = (base_gan + days) % 10
    zhi_idx = (base_zhi + days) % 12
    return {"gan": TIANGAN[gan_idx], "zhi": DIZHI[zhi_idx], "ganzhi": TIANGAN[gan_idx] + DIZHI[zhi_idx]}


def get_liu_yue(year):
    """获取流月 - 根据年干计算每月干支（五虎遁）"""
    year_gan = (year - 1984) % 10
    
    month_start_map = {
        0: 2,  # 甲年起丙寅 (甲=0)
        1: 4,  # 乙年起戊寅 (乙=1)
        2: 6,  # 丙年起庚寅 (丙=2)
        3: 8,  # 丁年起壬寅 (丁=3)
        4: 0,  # 戊年起甲寅 (戊=4)
        5: 2,  # 己年起丙寅 (己=5)
        6: 4,  # 庚年起戊寅 (庚=6)
        7: 6,  # 辛年起庚寅 (辛=7)
        8: 8,  # 壬年起壬寅 (壬=8)
        9: 0,  # 癸年起甲寅 (癸=9)
    }
    
    gan_start_idx = month_start_map[year_gan]
    result = []
    
    for month in range(1, 13):
        gan_idx = (gan_start_idx + month - 1) % 10
        zhi_idx = month % 12
        result.append({
            "month": month,
            "gan": TIANGAN[gan_idx],
            "zhi": DIZHI[zhi_idx],
            "ganzhi": TIANGAN[gan_idx] + DIZHI[zhi_idx]
        })
    
    return result


def get_liu_ri(year, month):
    """获取流日 - 返回该月每日干支"""
    days_in_month = cal.monthrange(year, month)[1]
    result = []
    
    for day in range(1, days_in_month + 1):
        day_ganzhi = get_day_ganzhi(year, month, day)
        lunar = Lunar.fromSolar(Solar.fromYmd(year, month, day))
        solar_term = lunar.getJie() or lunar.getQi() or ""
        
        result.append({
            "day": day,
            "gan": day_ganzhi["gan"],
            "zhi": day_ganzhi["zhi"],
            "ganzhi": day_ganzhi["ganzhi"],
            "lunar": f"{lunar.getMonth()}月{lunar.getDay()}日",
            "jieQi": solar_term
        })
    
    return result


def get_liu_shi(year, month, day):
    """获取流时 - 返回该日12时辰干支"""
    day_ganzhi = get_day_ganzhi(year, month, day)
    day_gan = day_ganzhi["gan"]
    
    # 五鼠遁口诀：甲己还生甲，乙庚丙作初，丙辛从戊起，丁壬庚子居，戊癸何方发，壬子是真途
    hour_start_map = {
        "甲": 0, "己": 0,  # 甲子时
        "乙": 2, "庚": 2,  # 丙子时
        "丙": 4, "辛": 4,  # 戊子时
        "丁": 6, "壬": 6,  # 庚子时
        "戊": 8, "癸": 8,  # 壬子时
    }
    
    gan_start_idx = hour_start_map.get(day_gan, 0)
    
    shichen_names = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]
    result = []
    
    for i, zhi in enumerate(shichen_names):
        gan_idx = (gan_start_idx + i) % 10
        result.append({
            "shichen": i + 1,
            "shichenName": shichen_names[i],
            "gan": TIANGAN[gan_idx],
            "zhi": zhi,
            "ganzhi": TIANGAN[gan_idx] + zhi
        })
    
    return result


async def handle_calendar(request):
    """万年历接口"""
    try:
        year = int(request.query.get("year", datetime.now().year))
        month = int(request.query.get("month", datetime.now().month))
        day = int(request.query.get("day", datetime.now().day))
        hour = int(request.query.get("hour", 12))
        
        solar = Solar(year, month, day, hour, 0, 0)
        lunar = Lunar.fromSolar(solar)
        
        prev_jieqi = lunar.getPrevJieQi()
        next_jieqi = lunar.getNextJieQi()
        
        liqiu_date = ""
        bailu_date = ""
        jieqi_table = lunar.getJieQiTable()
        for name, jieqi_solar in jieqi_table.items():
            if name == "立秋":
                liqiu_date = f"{jieqi_solar.getMonth()}月{jieqi_solar.getDay()}日"
            elif name == "白露":
                bailu_date = f"{jieqi_solar.getMonth()}月{jieqi_solar.getDay()}日"
        
        return web.json_response({
            "success": True,
            "data": {
                "lunar": {
                    "year": lunar.getYear(),
                    "month": lunar.getMonth(),
                    "day": lunar.getDay(),
                    "lunarStr": f"{lunar.getYear()}年{abs(lunar.getMonth())}月{lunar.getDay()}日",
                    "shengxiao": lunar.getYearShengXiao()
                },
                "constellation": get_constellation(month, day),
                "jianchu": get_jianchu(year, month, day),
                "xingxiu": get_xingxiu(year, month, day),
                "jieQi": prev_jieqi.getName() if prev_jieqi else "",
                "solarTerm": prev_jieqi.getName() if prev_jieqi else "",
                "nextJieQi": next_jieqi.getName() if next_jieqi else "",
                "liqiu": liqiu_date,
                "bailu": bailu_date,
                "dayGanzhi": get_day_ganzhi(year, month, day)
            }
        })
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=400)


async def handle_calendar_simple(request):
    """简化版万年历接口"""
    return await handle_calendar(request)


async def handle_liu_yue(request):
    """流月接口 - 获取指定年份12个月的干支"""
    try:
        year = int(request.query.get("year", datetime.now().year))
        
        liu_yue = get_liu_yue(year)
        
        return web.json_response({
            "success": True,
            "data": {
                "year": year,
                "liuYue": liu_yue
            }
        })
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=400)


async def handle_liu_ri(request):
    """流日接口 - 获取指定年月的每日干支"""
    try:
        year = int(request.query.get("year", datetime.now().year))
        month = int(request.query.get("month", datetime.now().month))
        
        liu_ri = get_liu_ri(year, month)
        
        return web.json_response({
            "success": True,
            "data": {
                "year": year,
                "month": month,
                "liuRi": liu_ri
            }
        })
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=400)


async def handle_liu_shi(request):
    """流时接口 - 获取指定年月的日12时辰干支"""
    try:
        year = int(request.query.get("year", datetime.now().year))
        month = int(request.query.get("month", datetime.now().month))
        day = int(request.query.get("day", datetime.now().day))
        
        liu_shi = get_liu_shi(year, month, day)
        
        return web.json_response({
            "success": True,
            "data": {
                "year": year,
                "month": month,
                "day": day,
                "liuShi": liu_shi
            }
        })
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=400)
