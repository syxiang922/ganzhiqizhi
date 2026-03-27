#!/usr/bin/env python3
"""
完整八字排盘API模块 - 增强版
包含：大运、流年、调候、金不换等
"""

import sys
sys.path.insert(0, '/root/.openclaw/workspace/bazi')

import json
from datetime import datetime, timedelta
from aiohttp import web
from lunar_python import Lunar, Solar

TIANGAN = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"]
DIZHI = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]

WUXING = {
    "甲": "木", "乙": "木", "丙": "火", "丁": "火", "戊": "土", "己": "土",
    "庚": "金", "辛": "金", "壬": "水", "癸": "水",
    "子": "水", "丑": "土", "寅": "木", "卯": "木", "辰": "土", "巳": "火",
    "午": "火", "未": "土", "申": "金", "酉": "金", "戌": "土", "亥": "水"
}

NAYIN = {
    "甲子": "海中金", "乙丑": "海中金", "丙寅": "炉中火", "丁卯": "炉中火", "戊辰": "大林木",
    "己巳": "大林木", "庚午": "路旁土", "辛未": "路旁土", "壬申": "剑锋金", "癸酉": "剑锋金",
    "甲戌": "山头火", "乙亥": "山头火", "丙子": "涧下水", "丁丑": "涧下水", "戊寅": "城头土",
    "己卯": "城头土", "庚辰": "白蜡金", "辛巳": "白蜡金", "壬午": "杨柳木", "癸未": "杨柳木",
    "甲申": "井泉水", "乙酉": "井泉水", "丙戌": "屋上土", "丁亥": "屋上土", "戊子": "霹雳火",
    "己丑": "霹雳火", "庚寅": "松柏木", "辛卯": "松柏木", "壬辰": "长流水", "癸巳": "长流水",
    "甲午": "砂石金", "乙未": "砂石金", "丙申": "山下火", "丁酉": "山下火", "戊戌": "平地木",
    "己亥": "平地木", "庚子": "壁上土", "辛丑": "壁上土", "壬寅": "金箔金", "癸卯": "金箔金",
    "甲辰": "覆灯火", "乙巳": "覆灯火", "丙午": "天河水", "丁未": "天河水", "戊申": "大驿土",
    "己酉": "大驿土", "庚戌": "钗钏金", "辛亥": "钗钏金", "壬子": "桑柘木", "癸丑": "桑柘木",
    "甲寅": "大溪水", "乙卯": "大溪水", "丙辰": "砂石金", "丁巳": "砂石金", "戊午": "路旁土",
    "己未": "路旁土", "庚申": "石榴木", "辛酉": "石榴木", "壬戌": "大海水", "癸亥": "大海水"
}

SHENGXIAO = {"子": "鼠", "丑": "牛", "寅": "虎", "卯": "兔", "辰": "龙", "巳": "蛇", "午": "马", "未": "羊", "申": "猴", "酉": "鸡", "戌": "狗", "亥": "猪"}

ZANGGAN = {
    "子": ["癸"], "丑": ["己", "癸", "辛"], "寅": ["甲", "丙", "戊"], "卯": ["乙"],
    "辰": ["戊", "乙", "癸"], "巳": ["丙", "庚", "戊"], "午": ["丁", "己"], "未": ["己", "丁", "乙"],
    "申": ["庚", "壬", "戊"], "酉": ["辛"], "戌": ["戊", "辛", "丁"], "亥": ["壬", "甲"]
}

SHISHEN = {
    "甲": {"甲": "比肩", "乙": "劫财", "丙": "食神", "丁": "伤官", "戊": "偏财", "己": "正财", "庚": "七杀", "辛": "正官", "壬": "偏印", "癸": "印星"},
    "乙": {"甲": "劫财", "乙": "比肩", "丙": "伤官", "丁": "食神", "戊": "正财", "己": "偏财", "庚": "正官", "辛": "七杀", "壬": "印星", "癸": "偏印"},
    "丙": {"甲": "偏印", "乙": "印星", "丙": "比肩", "丁": "劫财", "戊": "食神", "己": "伤官", "庚": "偏财", "辛": "正财", "壬": "七杀", "癸": "正官"},
    "丁": {"甲": "印星", "乙": "偏印", "丙": "劫财", "丁": "比肩", "戊": "伤官", "己": "食神", "庚": "正财", "辛": "偏财", "壬": "正官", "癸": "七杀"},
    "戊": {"甲": "七杀", "乙": "正官", "丙": "偏印", "丁": "印星", "戊": "比肩", "己": "劫财", "庚": "食神", "辛": "伤官", "壬": "偏财", "癸": "正财"},
    "己": {"甲": "正官", "乙": "七杀", "丙": "印星", "丁": "偏印", "戊": "劫财", "己": "比肩", "庚": "伤官", "辛": "食神", "壬": "正财", "癸": "偏财"},
    "庚": {"甲": "偏财", "乙": "正财", "丙": "七杀", "丁": "正官", "戊": "偏印", "己": "印星", "庚": "比肩", "辛": "劫财", "壬": "伤官", "癸": "食神"},
    "辛": {"甲": "正财", "乙": "偏财", "丙": "正官", "丁": "七杀", "戊": "印星", "己": "偏印", "庚": "劫财", "辛": "比肩", "壬": "食神", "癸": "伤官"},
    "壬": {"甲": "食神", "乙": "伤官", "丙": "偏财", "丁": "正财", "戊": "七杀", "己": "正官", "庚": "偏印", "辛": "印星", "壬": "比肩", "癸": "劫财"},
    "癸": {"甲": "伤官", "乙": "食神", "丙": "正财", "丁": "偏财", "戊": "正官", "己": "七杀", "庚": "印星", "辛": "偏印", "壬": "劫财", "癸": "比肩"}
}

# 调候
TIAOHOU = {
    "甲": {"子": "调候喜丙", "丑": "调候喜丙癸", "寅": "调候喜丙癸", "卯": "调候喜庚", "辰": "调候喜庚癸", "巳": "调候喜癸", "午": "调候喜壬", "未": "调候喜癸", "申": "调候喜壬", "酉": "调候喜壬", "戌": "调候喜辛壬", "亥": "调候喜庚辛"},
    "乙": {"子": "调候喜丙", "丑": "调候喜丙", "寅": "调候喜丙癸", "卯": "调候喜丙丁", "辰": "调候喜丙癸", "巳": "调候喜癸", "午": "调候喜癸", "未": "调候喜癸", "申": "调候喜壬", "酉": "调候喜壬癸", "戌": "调候喜辛壬", "亥": "调候喜庚辛"},
    "丙": {"子": "调候喜壬癸", "丑": "调候喜壬", "寅": "调候喜壬癸", "卯": "调候喜癸", "辰": "调候喜壬庚", "巳": "调候喜壬", "午": "调候喜壬癸", "未": "调候喜壬", "申": "调候喜壬", "酉": "调候喜壬辛", "戌": "调候喜壬", "亥": "调候喜甲"},
    "丁": {"子": "调候喜甲", "丑": "调候喜甲庚", "寅": "调候喜甲", "卯": "调候喜甲", "辰": "调候喜甲庚", "巳": "调候喜甲", "午": "调候喜壬", "未": "调候喜甲", "申": "调候喜甲", "酉": "调候喜甲", "戌": "调候喜甲", "亥": "调候喜甲"},
    "戊": {"子": "调候喜丙", "丑": "调候喜丙", "寅": "调候喜丙", "卯": "调候喜丙", "辰": "调候喜丙", "巳": "调候喜丙", "午": "调候喜癸", "未": "调候喜丙", "申": "调候喜丙", "酉": "调候喜丙", "戌": "调候喜丙", "亥": "调候喜甲"},
    "己": {"子": "调候喜丙", "丑": "调候喜丙", "寅": "调候喜丙", "卯": "调候喜丙", "辰": "调候喜丙", "巳": "调候喜丙", "午": "调候喜癸", "未": "调候喜丙", "申": "调候喜丙", "酉": "调候喜丙", "戌": "调候喜丙", "亥": "调候喜甲"},
    "庚": {"子": "调候喜丁", "丑": "调候喜丁", "寅": "调候喜丁", "卯": "调候喜丁", "辰": "调候喜丁", "巳": "调候喜壬", "午": "调候喜壬", "未": "调候喜丁", "申": "调候喜丁", "酉": "调候喜丁", "戌": "调候喜丁", "亥": "调候喜丙"},
    "辛": {"子": "调候喜壬", "丑": "调候喜壬", "寅": "调候喜壬", "卯": "调候喜壬", "辰": "调候喜壬", "巳": "调候喜壬", "午": "调候喜壬", "未": "调候喜壬", "申": "调候喜壬", "酉": "调候喜壬", "戌": "调候喜壬", "亥": "调候喜丙"},
    "壬": {"子": "调候喜戊", "丑": "调候喜戊", "寅": "调候喜戊", "卯": "调候喜戊", "辰": "调候喜戊", "巳": "调候喜戊", "午": "调候喜庚", "未": "调候喜戊", "申": "调候喜戊", "酉": "调候喜戊", "戌": "调候喜戊", "亥": "调候喜戊"},
    "癸": {"子": "调候喜辛", "丑": "调候喜辛", "寅": "调候喜辛", "卯": "调候喜辛", "辰": "调候喜辛", "巳": "调候喜辛", "午": "调候喜庚", "未": "调候喜辛", "申": "调候喜辛", "酉": "调候喜辛", "戌": "调候喜辛", "亥": "调候喜辛"}
}

def get_canggan_shishen(day_gan, canggan_list):
    result = []
    for cg in canggan_list:
        ss = SHISHEN.get(day_gan, {}).get(cg, "")
        result.append(ss)
    return result

# 十二长生顺序
CHANGSHENG = ["长生", "沐浴", "冠带", "临官", "帝旺", "衰", "病", "死", "墓", "绝", "胎", "养"]

# 十天干长生诀（天干对应的长生地支位置）
CHANGSHENG_START = {
    "甲": "亥", "乙": "午", "丙": "寅", "丁": "酉", "戊": "寅",
    "己": "酉", "庚": "巳", "辛": "子", "壬": "申", "癸": "卯"
}

def get_changsheng(gan, zhi):
    start_zhi = CHANGSHENG_START.get(gan, "")
    if not start_zhi:
        return ""
    start_idx = DIZHI.index(start_zhi)
    zhi_idx = DIZHI.index(zhi)
    changsheng_idx = (zhi_idx - start_idx + 12) % 12
    return CHANGSHENG[changsheng_idx]


def get_kongwang(gan, zhi):
    """计算空亡 - 甲子旬空亡戌亥，甲戌旬空亡申酉等"""
    gan_idx = TIANGAN.index(gan) if gan in TIANGAN else 0
    zhi_idx = DIZHI.index(zhi) if zhi in DIZHI else 0
    
    gan_base = (gan_idx // 2) * 2
    zhi_base = (zhi_idx // 2) * 2
    
    kong_gan = TIANGAN[(gan_base + 2) % 10]
    kong_zhi = DIZHI[(zhi_base + 2) % 12]
    
    if (gan_base + 2) % 10 == gan_idx and (zhi_base + 2) % 12 == zhi_idx:
        return ""
    
    return kong_gan + kong_zhi

def get_day_changsheng(day_gan, day_zhi, year_zhi, month_zhi, hour_zhi, year_gan, month_gan, time_gan):
    return {
        "yearGanChangsheng": get_changsheng(day_gan, year_zhi),
        "monthGanChangsheng": get_changsheng(day_gan, month_zhi),
        "dayGanChangsheng": get_changsheng(day_gan, day_zhi),
        "hourGanChangsheng": get_changsheng(day_gan, hour_zhi),
        "yearZizuoChangsheng": get_changsheng(year_gan, year_zhi),
        "monthZizuoChangsheng": get_changsheng(month_gan, month_zhi),
        "dayZizuoChangsheng": get_changsheng(day_gan, day_zhi),
        "hourZizuoChangsheng": get_changsheng(time_gan, hour_zhi)
    }

# ==================== 神煞系统 ====================

# 天乙贵人（以日干为主，查天贵人口诀）
TIANYI = {
    "甲": ["丑", "未"], "乙": ["子", "申"], "丙": ["亥", "酉"], "丁": ["亥", "酉"],
    "戊": ["丑", "未"], "己": ["子", "申"], "庚": ["午", "寅"], "辛": ["午", "寅"],
    "壬": ["卯", "巳"], "癸": ["卯", "巳"]
}

# 太极贵人
TAIJI = {
    "甲": "子", "乙": "午", "丙": "午", "丁": "亥", "戊": "亥",
    "己": "子", "庚": "寅", "辛": "酉", "壬": "卯", "癸": "戌"
}

# 文昌贵人
WENCHANG = {
    "甲": "巳", "乙": "午", "丙": "申", "丁": "酉", "戊": "申",
    "己": "酉", "庚": "亥", "辛": "子", "壬": "寅", "癸": "卯"
}

# 魁罡贵人
KUIGANG = ["辰", "戌"]

# 月德贵人（以月支为主）
YUEDE = {
    "寅": "丙", "卯": "甲", "辰": "壬", "巳": "丙", "午": "甲",
    "未": "壬", "申": "庚", "酉": "丙", "戌": "甲", "亥": "壬",
    "子": "庚", "丑": "丙"
}

# 天德贵人（以月支为主）
TIANDE = {
    "子": "丁", "丑": "申", "寅": "壬", "卯": "辛亥", "辰": "甲",
    "巳": "癸", "午": "甲", "未": "寅", "申": "丙", "酉": "壬",
    "戌": "辛", "亥": "乙"
}

# 国印贵人
GUOYIN = {
    "甲": "戌", "乙": "亥", "丙": "子", "丁": "丑", "戊": "寅",
    "己": "卯", "庚": "辰", "辛": "巳", "壬": "午", "癸": "未"
}

# 禄神
LUSHEN = {
    "甲": "寅", "乙": "卯", "丙": "巳", "丁": "午", "戊": "巳",
    "己": "午", "庚": "申", "辛": "酉", "壬": "亥", "癸": "子"
}

# 羊刃（以日干为主）
YANGREN = {
    "甲": "卯", "乙": "寅", "丙": "午", "丁": "巳", "戊": "午",
    "己": "巳", "庚": "酉", "辛": "申", "壬": "子", "癸": "亥"
}

# 驿马（以年支为主）
YIMA = {
    "子": "寅", "丑": "亥", "寅": "申", "卯": "巳", "辰": "寅",
    "巳": "亥", "午": "申", "未": "巳", "申": "寅", "酉": "亥",
    "戌": "申", "亥": "巳"
}

# 桃花（以年支为主）
TAOHUA = {
    "子": "卯", "丑": "午", "寅": "子", "卯": "午", "辰": "卯",
    "巳": "午", "午": "子", "未": "午", "申": "子", "酉": "午",
    "戌": "卯", "亥": "午"
}

# 华盖（以年支为主）
HUAGAI = {
    "子": "辰", "丑": "丑", "寅": "戌", "卯": "未", "辰": "辰",
    "巳": "丑", "午": "戌", "未": "未", "申": "辰", "酉": "丑",
    "戌": "戌", "亥": "未"
}

# 将星（以年支为主）
JIANGXING = {
    "子": "子", "丑": "酉", "寅": "午", "卯": "卯", "辰": "子",
    "巳": "酉", "午": "午", "未": "卯", "申": "子", "酉": "酉",
    "戌": "午", "亥": "卯"
}

# 劫煞（以年支为主）
JIESHA = {
    "子": "巳", "丑": "寅", "寅": "亥", "卯": "申", "辰": "巳",
    "巳": "寅", "午": "亥", "未": "申", "申": "巳", "酉": "寅",
    "戌": "亥", "亥": "申"
}

# 灾煞（以年支为主）
ZAISHA = {
    "子": "午", "丑": "卯", "寅": "子", "卯": "酉", "辰": "午",
    "巳": "卯", "午": "子", "未": "酉", "申": "午", "酉": "卯",
    "戌": "子", "亥": "酉"
}

# 勾绞（以年支为主）
GOUJIAO = {
    "子": "辰", "丑": "卯", "寅": "戌", "卯": "酉", "辰": "辰",
    "巳": "卯", "午": "戌", "未": "酉", "申": "辰", "酉": "卯",
    "戌": "戌", "亥": "酉"
}

# 孤辰寡宿（以年支和月支为主）
GUBEN = ["寅", "巳", "申"]
GUASU = ["丑", "卯", "戌"]

# 亡神（以年支为主）
WANGSHEN = {
    "子": "亥", "丑": "申", "寅": "巳", "卯": "寅", "辰": "亥",
    "巳": "申", "午": "巳", "未": "寅", "申": "亥", "酉": "申",
    "戌": "巳", "亥": "寅"
}

# 金神（时支为主）
JINSHEN = ["巳", "丑"]

# 阴差阳错（以日干支为主）
YINCHA = ["丙子", "丁丑", "戊寅", "辛丑", "壬寅", "癸卯"]
YANGCHA = ["丙午", "丁未", "戊申", "辛戌", "壬亥", "癸巳"]

# 红鸾（以年支为主）
HONGLUAN = {
    "子": "卯", "丑": "戌", "寅": "酉", "卯": "申", "辰": "未",
    "巳": "午", "午": "巳", "未": "辰", "申": "卯", "酉": "寅",
    "戌": "丑", "亥": "子"
}

# 天喜（以年支为主）
TIANXI = {
    "子": "酉", "丑": "申", "寅": "未", "卯": "午", "辰": "巳",
    "巳": "辰", "午": "卯", "未": "寅", "申": "丑", "酉": "子",
    "戌": "亥", "亥": "戌"
}

# 八专（以日支为主）
BAZHUAN = ["子", "卯", "午", "酉"]

# 九丑（以日干支为主）
JIUCHOU = ["戊子", "丁酉", "戊酉", "壬子", "壬午", "辛酉", "辛卯", "癸未", "癸丑"]

# 天罗地网（以日支为主）
TIANLUO = ["戌", "亥"]
DIWANG = ["辰", "巳"]

# 寡宿（以年支为主）
GUASU_ZHU = {
    "子": "戌", "丑": "戌", "寅": "丑", "卯": "丑", "辰": "丑",
    "巳": "辰", "午": "辰", "未": "辰", "申": "未", "酉": "未",
    "戌": "未", "亥": "丑"
}

# 孤辰（以年支为主）
GUCHEN = {
    "子": "寅", "丑": "寅", "寅": "巳", "卯": "巳", "辰": "巳",
    "巳": "申", "午": "申", "未": "申", "申": "亥", "酉": "亥",
    "戌": "亥", "亥": "寅"
}

# 埋儿煞（以年支为主）
MAIERSHA = {
    "子": "丑", "丑": "未", "寅": "戌", "卯": "丑", "辰": "未",
    "巳": "戌", "午": "丑", "未": "未", "申": "戌", "酉": "丑",
    "戌": "未", "亥": "戌"
}

def analyze_shenxian(year_gan, year_zhi, month_gan, month_zhi, day_gan, day_zhi, hour_gan, hour_zhi, gender="男"):
    result = []
    
    # 天乙贵人
    tianyi_list = TIANYI.get(day_gan, [])
    if year_zhi in tianyi_list or month_zhi in tianyi_list or hour_zhi in tianyi_list:
        result.append("天乙贵人")
    
    # 太极贵人
    if TAIJI.get(day_gan) in [year_zhi, month_zhi, day_zhi, hour_zhi]:
        result.append("太极贵人")
    
    # 文昌贵人
    if WENCHANG.get(day_gan) in [year_zhi, month_zhi, day_zhi, hour_zhi]:
        result.append("文昌贵人")
    
    # 魁罡贵人
    if day_zhi in KUIGANG:
        result.append("魁罡")
    if year_zhi in KUIGANG or month_zhi in KUIGANG or hour_zhi in KUIGANG:
        result.append("天魁")
    
    # 月德贵人
    if YUEDE.get(month_zhi) == day_gan or YUEDE.get(month_zhi) == hour_gan:
        result.append("月德贵人")
    
    # 天德贵人
    tande = TIANDE.get(month_zhi, "")
    if tande:
        if isinstance(tande, list):
            if any(t in [year_zhi, month_zhi, day_zhi, hour_zhi] for t in tande):
                result.append("天德贵人")
        elif tande in [year_zhi, month_zhi, day_zhi, hour_zhi]:
            result.append("天德贵人")
    
    # 国印贵人
    if GUOYIN.get(day_gan) in [year_zhi, month_zhi, day_zhi, hour_zhi]:
        result.append("国印贵人")
    
    # 禄神
    lushen = LUSHEN.get(day_gan, "")
    if lushen in [year_zhi, month_zhi, hour_zhi]:
        result.append("禄神")
    if lushen == day_zhi:
        result.append("建禄")
    
    # 羊刃
    yangren = YANGREN.get(day_gan, "")
    if yangren in [year_zhi, month_zhi, hour_zhi]:
        result.append("羊刃")
    if yangren == hour_zhi:
        result.append("时刃")
    
    # 驿马
    yima = YIMA.get(year_zhi, "")
    if yima in [month_zhi, hour_zhi]:
        result.append("驿马")
    if yima == hour_zhi:
        result.append("真驿马")
    
    # 桃花
    taohua = TAOHUA.get(year_zhi, "")
    if taohua in [month_zhi, hour_zhi]:
        result.append("桃花")
    if taohua == hour_zhi:
        result.append("墙外桃花")
    
    # 华盖
    huagai = HUAGAI.get(year_zhi, "")
    if huagai in [month_zhi, day_zhi, hour_zhi]:
        result.append("华盖")
    
    # 将星
    jiangxing = JIANGXING.get(year_zhi, "")
    if jiangxing in [month_zhi, day_zhi, hour_zhi]:
        result.append("将星")
    
    # 劫煞
    jiesha = JIESHA.get(year_zhi, "")
    if jiesha in [month_zhi, day_zhi, hour_zhi]:
        result.append("劫煞")
    
    # 灾煞
    zaisha = ZAISHA.get(year_zhi, "")
    if zaisha in [month_zhi, day_zhi, hour_zhi]:
        result.append("灾煞")
    
    # 勾绞
    goujiao = GOUJIAO.get(year_zhi, "")
    if goujiao in [month_zhi, day_zhi, hour_zhi]:
        result.append("勾绞")
    
    # 孤辰寡宿
    guchen = GUCHEN.get(year_zhi, "")
    guasu_zhu = GUASU_ZHU.get(year_zhi, "")
    if guchen in [month_zhi, day_zhi, hour_zhi]:
        result.append("孤辰")
    if guasu_zhu in [month_zhi, day_zhi, hour_zhi]:
        result.append("寡宿")
    
    # 亡神
    wangshen = WANGSHEN.get(year_zhi, "")
    if wangshen in [month_zhi, day_zhi, hour_zhi]:
        result.append("亡神")
    
    # 金神
    if hour_zhi in JINSHEN:
        result.append("金神")
    
    # 阴差阳错
    day_gz = day_gan + day_zhi
    if day_gz in YINCHA:
        result.append("阴差")
    if day_gz in YANGCHA:
        result.append("阳错")
    
    # 红鸾天喜
    hongluan = HONGLUAN.get(year_zhi, "")
    tianxi = TIANXI.get(year_zhi, "")
    if hongluan == day_zhi or hongluan == month_zhi:
        result.append("红鸾")
    if tianxi == day_zhi or tianxi == month_zhi:
        result.append("天喜")
    
    # 八专
    if day_zhi in BAZHUAN:
        result.append("八专")
    
    # 九丑
    if day_gz in JIUCHOU:
        result.append("九丑")
    
    # 天罗地网
    if hour_zhi in TIANLUO:
        result.append("天罗")
    if hour_zhi in DIWANG:
        result.append("地网")
    
    # 埋儿煞
    maiersha = MAIERSHA.get(year_zhi, "")
    if maiersha in [month_zhi, day_zhi, hour_zhi]:
        result.append("埋儿煞")
    
    return list(set(result))  # 去重


def analyze_shensha_detail(year_gan, year_zhi, month_gan, month_zhi, day_gan, day_zhi, hour_gan, hour_zhi, gender="男"):
    detail = {}
    
    # 天乙贵人
    tianyi_list = TIANYI.get(day_gan, [])
    tianyi_pos = []
    if year_zhi in tianyi_list: tianyi_pos.append("年支")
    if month_zhi in tianyi_list: tianyi_pos.append("月支")
    if hour_zhi in tianyi_list: tianyi_pos.append("时支")
    if tianyi_pos:
        detail["天乙贵人"] = {"位置": "/".join(tianyi_pos), "贵神": "".join(tianyi_list)}
    
    # 太极贵人
    taiji = TAIJI.get(day_gan, "")
    if taiji:
        taiji_pos = []
        if taiji == year_zhi: taiji_pos.append("年支")
        if taiji == month_zhi: taiji_pos.append("月支")
        if taiji == day_zhi: taiji_pos.append("日支")
        if taiji == hour_zhi: taiji_pos.append("时支")
        if taiji_pos:
            detail["太极贵人"] = {"位置": "/".join(taiji_pos), "贵神": taiji}
    
    # 文昌贵人
    wenchang = WENCHANG.get(day_gan, "")
    if wenchang:
        wenchang_pos = []
        if wenchang == year_zhi: wenchang_pos.append("年支")
        if wenchang == month_zhi: wenchang_pos.append("月支")
        if wenchang == day_zhi: wenchang_pos.append("日支")
        if wenchang == hour_zhi: wenchang_pos.append("时支")
        if wenchang_pos:
            detail["文昌贵人"] = {"位置": "/".join(wenchang_pos), "贵神": wenchang}
    
    # 禄神
    lushen = LUSHEN.get(day_gan, "")
    lushen_pos = []
    if lushen == year_zhi: lushen_pos.append("年支")
    if lushen == month_zhi: lushen_pos.append("月支")
    if lushen == day_zhi: lushen_pos.append("日支")
    if lushen == hour_zhi: lushen_pos.append("时支")
    if lushen_pos:
        detail["禄神"] = {"位置": "/".join(lushen_pos)}
    
    # 羊刃
    yangren = YANGREN.get(day_gan, "")
    yangren_pos = []
    if yangren == year_zhi: yangren_pos.append("年支")
    if yangren == month_zhi: yangren_pos.append("月支")
    if yangren == day_zhi: yangren_pos.append("日支")
    if yangren == hour_zhi: yangren_pos.append("时支")
    if yangren_pos:
        detail["羊刃"] = {"位置": "/".join(yangren_pos)}
    
    # 驿马
    yima = YIMA.get(year_zhi, "")
    yima_pos = []
    if yima == year_zhi: yima_pos.append("年支")
    if yima == month_zhi: yima_pos.append("月支")
    if yima == day_zhi: yima_pos.append("日支")
    if yima == hour_zhi: yima_pos.append("时支")
    if yima_pos:
        detail["驿马"] = {"位置": "/".join(yima_pos)}
    
    # 桃花
    taohua = TAOHUA.get(year_zhi, "")
    taohua_pos = []
    if taohua == year_zhi: taohua_pos.append("年支")
    if taohua == month_zhi: taohua_pos.append("月支")
    if taohua == day_zhi: taohua_pos.append("日支")
    if taohua == hour_zhi: taohua_pos.append("时支")
    if taohua_pos:
        detail["桃花"] = {"位置": "/".join(taohua_pos)}
    
    # 华盖
    huagai = HUAGAI.get(year_zhi, "")
    huagai_pos = []
    if huagai == year_zhi: huagai_pos.append("年支")
    if huagai == month_zhi: huagai_pos.append("月支")
    if huagai == day_zhi: huagai_pos.append("日支")
    if huagai == hour_zhi: huagai_pos.append("时支")
    if huagai_pos:
        detail["华盖"] = {"位置": "/".join(huagai_pos)}
    
    # 魁罡
    if day_zhi in KUIGANG:
        detail["魁罡"] = {"说明": "日支为魁罡"}
    
    # 月德贵人
    if YUEDE.get(month_zhi) == day_gan:
        detail["月德贵人"] = {"说明": "月德合日主"}
    if YUEDE.get(month_zhi) == hour_gan:
        detail["月德贵人"] = {"说明": "月德合时主"}
    
    # 天德贵人
    tande = TIANDE.get(month_zhi, "")
    if tande:
        detail["天德贵人"] = {"说明": f"天德在{tande}"}
    
    # 劫煞
    jiesha = JIESHA.get(year_zhi, "")
    jiesha_pos = []
    if jiesha == year_zhi: jiesha_pos.append("年支")
    if jiesha == month_zhi: jiesha_pos.append("月支")
    if jiesha == day_zhi: jiesha_pos.append("日支")
    if jiesha == hour_zhi: jiesha_pos.append("时支")
    if jiesha_pos:
        detail["劫煞"] = {"位置": "/".join(jiesha_pos)}
    
    # 灾煞
    zaisha = ZAISHA.get(year_zhi, "")
    zaisha_pos = []
    if zaisha == year_zhi: zaisha_pos.append("年支")
    if zaisha == month_zhi: zaisha_pos.append("月支")
    if zaisha == day_zhi: zaisha_pos.append("日支")
    if zaisha == hour_zhi: zaisha_pos.append("时支")
    if zaisha_pos:
        detail["灾煞"] = {"位置": "/".join(zaisha_pos)}
    
    # 孤辰寡宿
    guchen = GUCHEN.get(year_zhi, "")
    guasu_zhu = GUASU_ZHU.get(year_zhi, "")
    guchen_pos = []
    guasu_pos = []
    for pos, zhi in [("年支", year_zhi), ("月支", month_zhi), ("日支", day_zhi), ("时支", hour_zhi)]:
        if zhi == guchen: guchen_pos.append(pos)
        if zhi == guasu_zhu: guasu_pos.append(pos)
    if guchen_pos:
        detail["孤辰"] = {"位置": "/".join(guchen_pos)}
    if guasu_pos:
        detail["寡宿"] = {"位置": "/".join(guasu_pos)}
    
    # 亡神
    wangshen = WANGSHEN.get(year_zhi, "")
    wangshen_pos = []
    if wangshen == year_zhi: wangshen_pos.append("年支")
    if wangshen == month_zhi: wangshen_pos.append("月支")
    if wangshen == day_zhi: wangshen_pos.append("日支")
    if wangshen == hour_zhi: wangshen_pos.append("时支")
    if wangshen_pos:
        detail["亡神"] = {"位置": "/".join(wangshen_pos)}
    
    # 阴差阳错
    day_gz = day_gan + day_zhi
    if day_gz in YINCHA:
        detail["阴差"] = {"说明": f"日柱{day_gz}为阴差日"}
    if day_gz in YANGCHA:
        detail["阳错"] = {"说明": f"日柱{day_gz}为阳错日"}
    
    # 红鸾天喜
    hongluan = HONGLUAN.get(year_zhi, "")
    tianxi = TIANXI.get(year_zhi, "")
    if hongluan in [month_zhi, day_zhi]:
        detail["红鸾"] = {"说明": f"红鸾在{hongluan}"}
    if tianxi in [month_zhi, day_zhi]:
        detail["天喜"] = {"说明": f"天喜在{tianxi}"}
    
    # 八专
    if day_zhi in BAZHUAN:
        detail["八专"] = {"说明": f"日支{day_zhi}为八专日"}
    
    # 九丑
    if day_gz in JIUCHOU:
        detail["九丑"] = {"说明": f"日柱{day_gz}为九丑日"}
    
    # 天罗地网
    if hour_zhi in TIANLUO:
        detail["天罗"] = {"说明": f"时支{hour_zhi}为天罗"}
    if hour_zhi in DIWANG:
        detail["地网"] = {"说明": f"时支{hour_zhi}为地网"}
    
    # 金神
    if hour_zhi in JINSHEN:
        detail["金神"] = {"说明": f"时支{hour_zhi}为金神"}
    
    return detail


def analyze_shensha_by_zhu(year_gan, year_zhi, month_gan, month_zhi, day_gan, day_zhi, hour_gan, hour_zhi, gender="男"):
    """按四柱分组的神煞分析"""
    result = {
        "year": [],
        "month": [],
        "day": [],
        "hour": []
    }
    
    # 年柱神煞（基于年干、年支）
    # 驿马
    yima = YIMA.get(year_zhi, "")
    if yima:
        result["year"].append("驿马")
    
    # 桃花
    taohua = TAOHUA.get(year_zhi, "")
    if taohua:
        result["year"].append("桃花")
    
    # 华盖
    huagai = HUAGAI.get(year_zhi, "")
    if huagai:
        result["year"].append("华盖")
    
    # 劫煞
    jiesha = JIESHA.get(year_zhi, "")
    if jiesha:
        result["year"].append("劫煞")
    
    # 灾煞
    zaisha = ZAISHA.get(year_zhi, "")
    if zaisha:
        result["year"].append("灾煞")
    
    # 孤辰
    guchen = GUCHEN.get(year_zhi, "")
    if guchen:
        result["year"].append("孤辰")
    
    # 寡宿
    guasu_zhu = GUASU_ZHU.get(year_zhi, "")
    if guasu_zhu:
        result["year"].append("寡宿")
    
    # 亡神
    wangshen = WANGSHEN.get(year_zhi, "")
    if wangshen:
        result["year"].append("亡神")
    
    # 天德贵人
    tande = TIANDE.get(month_zhi, "")
    if tande:
        result["year"].append("天德贵人")
    
    # 红鸾
    hongluan = HONGLUAN.get(year_zhi, "")
    if hongluan:
        result["year"].append("红鸾")
    
    # 天喜
    tianxi = TIANXI.get(year_zhi, "")
    if tianxi:
        result["year"].append("天喜")
    
    # 文昌贵人
    wenchang = WENCHANG.get(day_gan, "")
    if wenchang and wenchang == year_zhi:
        result["year"].append("文昌贵人")
    
    # 月柱神煞（基于月干、月支）
    # 月德贵人
    if YUEDE.get(month_zhi) == day_gan:
        result["month"].append("月德贵人")
    
    # 天德贵人
    if tande:
        result["month"].append("天德贵人")
    
    # 红鸾天喜
    if hongluan and (hongluan == month_zhi or tianxi == month_zhi):
        if "红鸾" not in result["month"]: result["month"].append("红鸾")
        if "天喜" not in result["month"]: result["month"].append("天喜")
    
    # 驿马桃花
    if yima and yima == month_zhi:
        if "驿马" not in result["month"]: result["month"].append("驿马")
    if taohua and taohua == month_zhi:
        if "桃花" not in result["month"]: result["month"].append("桃花")
    
    # 日柱神煞（基于日干、日支）
    # 禄神
    lushen = LUSHEN.get(day_gan, "")
    if lushen and lushen == day_zhi:
        result["day"].append("禄神")
    
    # 羊刃
    yangren = YANGREN.get(day_gan, "")
    if yangren and yangren == day_zhi:
        result["day"].append("羊刃")
    
    # 天乙贵人
    tianyi_list = TIANYI.get(day_gan, [])
    if year_zhi in tianyi_list or month_zhi in tianyi_list or hour_zhi in tianyi_list:
        result["day"].append("天乙贵人")
    
    # 文昌贵人
    if wenchang and wenchang == day_zhi:
        if "文昌贵人" not in result["day"]: result["day"].append("文昌贵人")
    
    # 太极贵人
    taiji = TAIJI.get(day_gan, "")
    if taiji and taiji == day_zhi:
        result["day"].append("太极贵人")
    
    # 魁罡
    if day_zhi in KUIGANG:
        result["day"].append("魁罡")
    
    # 桃花
    if taohua and taohua == day_zhi:
        if "桃花" not in result["day"]: result["day"].append("桃花")
    
    # 阴差
    day_gz = day_gan + day_zhi
    if day_gz in YINCHA:
        result["day"].append("阴差")
    
    # 阳错
    if day_gz in YANGCHA:
        result["day"].append("阳错")
    
    # 八专
    if day_zhi in BAZHUAN:
        result["day"].append("八专")
    
    # 九丑
    if day_gz in JIUCHOU:
        result["day"].append("九丑")
    
    # 时柱神煞（基于时干、时支）
    # 天乙贵人
    if hour_zhi in tianyi_list:
        if "天乙贵人" not in result["hour"]: result["hour"].append("天乙贵人")
    
    # 华盖
    if huagai and huagai == hour_zhi:
        if "华盖" not in result["hour"]: result["hour"].append("华盖")
    
    # 桃花
    if taohua and taohua == hour_zhi:
        result["hour"].append("墙外桃花")
    
    # 羊刃
    if yangren and yangren == hour_zhi:
        result["hour"].append("时刃")
    
    # 天罗
    if hour_zhi in TIANLUO:
        result["hour"].append("天罗")
    
    # 地网
    if hour_zhi in DIWANG:
        result["hour"].append("地网")
    
    # 金神
    if hour_zhi in JINSHEN:
        result["hour"].append("金神")
    
    # 去重并返回
    result["year"] = list(set(result["year"]))
    result["month"] = list(set(result["month"]))
    result["day"] = list(set(result["day"]))
    result["hour"] = list(set(result["hour"]))
    
    return result


def get_zhi_relation(zhi1, zhi2):
    relations = []
    he = {"子": "丑", "丑": "子", "寅": "亥", "亥": "寅", "卯": "戌", "戌": "卯", "辰": "酉", "酉": "辰", "巳": "申", "申": "巳", "午": "未", "未": "午"}
    if he.get(zhi1) == zhi2 or he.get(zhi2) == zhi1: relations.append("六合")
    chong = {"子": "午", "午": "子", "丑": "未", "未": "丑", "寅": "申", "申": "寅", "卯": "酉", "酉": "卯", "辰": "戌", "戌": "辰", "巳": "亥", "亥": "巳"}
    if chong.get(zhi1) == zhi2 or chong.get(zhi2) == zhi1: relations.append("六冲")
    return relations if relations else ["无"]

def get_gan_ke(gan1, gan2):
    ke_map = {"甲": "戊", "乙": "己", "丙": "庚", "丁": "辛", "戊": "壬", "己": "癸", "庚": "甲", "辛": "乙", "壬": "丙", "癸": "丁"}
    if ke_map.get(gan1) == gan2: return f"{gan1}克{gan2}"
    if ke_map.get(gan2) == gan1: return f"{gan2}克{gan1}"
    return "无"

def get_wuxing_strength(ganzhi_list):
    wuxing = {"木": 0, "火": 0, "土": 0, "金": 0, "水": 0}
    for gz in ganzhi_list:
        w = WUXING.get(gz[0], ""); w2 = WUXING.get(gz[1], "")
        if w: wuxing[w] = wuxing.get(w, 0) + 1
        if w2: wuxing[w2] = wuxing.get(w2, 0) + 1
    return wuxing

def get_ming_gong(month_zhi, day_zhi, hour_zhi):
    month_zhi_idx = DIZHI.index(month_zhi) if month_zhi in DIZHI else 0
    hour_zhi_idx = DIZHI.index(hour_zhi) if hour_zhi in DIZHI else 0
    return DIZHI[(12 - month_zhi_idx + hour_zhi_idx) % 12]


JIE_24 = [
    "小寒", "大寒", "立春", "雨水", "惊蛰", "春分",
    "清明", "谷雨", "立夏", "小满", "芒种", "夏至",
    "小暑", "大暑", "立秋", "处暑", "白露", "秋分",
    "寒露", "霜降", "立冬", "小雪", "大雪", "冬至"
]

JIE_DATES_2025 = {
    "小寒": (1, 5), "大寒": (1, 20), "立春": (2, 3), "雨水": (2, 18), "惊蛰": (3, 5), "春分": (3, 20),
    "清明": (4, 4), "谷雨": (4, 19), "立夏": (5, 5), "小满": (5, 20), "芒种": (6, 5), "夏至": (6, 21),
    "小暑": (7, 7), "大暑": (7, 22), "立秋": (8, 7), "处暑": (8, 22), "白露": (9, 7), "秋分": (9, 22),
    "寒露": (10, 8), "霜降": (10, 23), "立冬": (11, 7), "小雪": (11, 22), "大雪": (12, 6), "冬至": (12, 21)
}


def get_solar_term_for_birth(birth_solar, is_shun):
    """根据八字找到正确的节气（基于阳历日期，非阴历位置）"""
    birth_lunar = Lunar.fromSolar(birth_solar)
    lunar_year = birth_lunar.getYear()
    
    l = Lunar.fromYmdHms(lunar_year, 1, 15, 12, 0, 0)
    table = l.getJieQiTable()
    
    term_list = []
    seen_dates = set()
    for k, v in table.items():
        s = v
        dt = datetime(s.getYear(), s.getMonth(), s.getDay())
        if dt not in seen_dates:
            seen_dates.add(dt)
            term_list.append((dt, k))
    
    term_list.sort()
    birth_dt = datetime(birth_solar.getYear(), birth_solar.getMonth(), birth_solar.getDay(), birth_solar.getHour(), birth_solar.getMinute())
    
    next_t, prev_t = None, None
    for dt, k in term_list:
        if dt > birth_dt:
            next_t = (dt, k)
            break
        prev_t = (dt, k)
    
    return next_t if is_shun else prev_t, birth_dt


def get_qiyun_info(birth_year, birth_month, birth_day, birth_hour, birth_minute, day_gan, gender="男"):
    """计算起运/交运信息
    顺排：阳男/阴女，找生日之后最近的节
    逆排：阴男/阳女，找生日之前最近的节
    起运年龄计算（传统子平派）：
    - 3天 = 1岁
    - 1天 = 4个月
    - 1时辰 = 10天
    """
    yang_gan = ["甲", "丙", "戊", "庚", "壬"]
    yang_gan_idx = {"甲": 0, "丙": 2, "戊": 4, "庚": 6, "壬": 8}

    is_yang_gan = day_gan in yang_gan
    is_shun = (gender == "男" and is_yang_gan) or (gender == "女" and not is_yang_gan)

    birth_solar = Solar(birth_year, birth_month, birth_day, birth_hour, birth_minute, 0)
    birth_datetime = datetime(birth_year, birth_month, birth_day, birth_hour, birth_minute)

    (target_dt, target_key), _ = get_solar_term_for_birth(birth_solar, is_shun)
    target_name = {
        'LI_CHUN': '立春', 'YUSHUI': '雨水', 'JING_ZHE': '惊蛰', 'CHUN_FEN': '春分',
        'QING_MING': '清明', 'GU_YU': '谷雨', 'LI_XIA': '立夏', 'XIAO_MAN': '小满',
        'MANG_ZHONG': '芒种', 'XIA_ZHI': '夏至', 'XIAO_SHU': '小暑', 'DA_SHU': '大暑',
        'LI_QIU': '立秋', 'CHU_SHU': '处暑', 'BAI_LU': '白露', 'QIU_FEN': '秋分',
        'HAN_LU': '寒露', 'SHUANG_JIANG': '霜降', 'LI_DONG': '立冬', 'XIAO_XUE': '小雪',
        'DA_XUE': '大雪', 'DONG_ZHI': '冬至', 'XIAO_HAN': '小寒', 'DA_HAN': '大寒'
    }.get(target_key, target_key)
    target_jie = datetime(target_dt.year, target_dt.month, target_dt.day, 0, 0)

    diff = target_jie - birth_datetime if is_shun else birth_datetime - target_jie
    total_seconds = diff.total_seconds()
    total_hours = total_seconds / 3600

    years = int(total_hours // 72)
    remaining_hours = total_hours % 72
    remaining_days = int(remaining_hours // 24)
    remaining_hour_units = remaining_hours % 24

    months = remaining_days * 4 + int(remaining_hour_units * 10 / 24)
    if months >= 12:
        years += months // 12
        months = months % 12

    qiyun_age = f"{years}岁{months}月0天"
    qiyun_date = birth_datetime + timedelta(days=years * 3 * 30 + months * 30)

    dayun_start_gan = yang_gan_idx.get(day_gan, 0)
    jiaoyun_list = []
    for i in range(10):
        jiaoyun_year = qiyun_date.year + i * 10
        jiaoyun_gan = TIANGAN[(dayun_start_gan + i) % 10]
        jiaoyun_list.append({
            "年份": str(jiaoyun_year),
            "干支": jiaoyun_gan,
            "交运日期": f"{jiaoyun_year}年{target_name}后"
        })

    return {
        "起运年龄": qiyun_age,
        "起运日期": f"{qiyun_date.year}-{qiyun_date.month:02d}-{qiyun_date.day:02d}",
        "目标节气": target_name,
        "顺逆": "顺排" if is_shun else "逆排",
        "交运": jiaoyun_list[:5]
    }


def get_xiaoyun(birth_year, birth_month, birth_day, birth_hour, time_gan, time_zhi, year_gan, gender="男", count=None, qiYun_age_years=0, method="nianzhu"):
    """计算小运
    古法（默认）：以年柱为起点，男顺女逆
    子平法：以时柱为起点，顺排：阳男/阴女，逆排：阴男/阳女
    小运只计算未交大运前的年限
    """
    if method == "shizhu":
        yang_gan = ["甲", "丙", "戊", "庚", "壬"]
        is_yang_year = year_gan in yang_gan
        is_shun = (gender == "男" and is_yang_year) or (gender == "女" and not is_yang_year)
        base_gan, base_zhi = time_gan, time_zhi
    else:
        base_gan, base_zhi = year_gan, None
        is_shun = gender == "男"
    
    base_gan_idx = TIANGAN.index(base_gan) if base_gan in TIANGAN else 0
    if base_zhi is None:
        base_zhi_idx = (birth_year - 1984) % 12
    else:
        base_zhi_idx = DIZHI.index(base_zhi) if base_zhi in DIZHI else 0
    
    direction = 1 if is_shun else -1
    
    if count is None:
        count = max(0, qiYun_age_years)
    
    xiaoyun_list = []
    for i in range(count):
        gan_idx = (base_gan_idx + direction * i) % 10
        zhi_idx = (base_zhi_idx + direction * i) % 12
        
        lichun_year = birth_year + i
        try:
            solar = Solar.fromYmd(lichun_year, 2, 4)
            lunar = Lunar.fromSolar(solar)
            lichun_date = f"{lunar.getMonth()}月{lunar.getDay()}日"
        except:
            lichun_date = "立春"
        
        xiaoyun_list.append({
            "年份": str(birth_year + i),
            "小运": TIANGAN[gan_idx] + DIZHI[zhi_idx],
            "换运时间": lichun_date
        })
    
    return xiaoyun_list


def calc_pillar_shensha(year_gan, year_zhi, month_gan, month_zhi, day_gan, day_zhi, hour_gan, hour_zhi, gender="男"):
    """计算四柱神煞列表"""
    shensha_list = []
    
    # 天乙贵人
    tianyi_list = TIANYI.get(day_gan, [])
    if year_zhi in tianyi_list or month_zhi in tianyi_list or hour_zhi in tianyi_list:
        shensha_list.append("天乙贵人")
    
    # 文昌贵人
    wenchang = WENCHANG.get(day_gan, "")
    if wenchang and (wenchang == year_zhi or wenchang == month_zhi or wenchang == hour_zhi):
        shensha_list.append("文昌贵人")
    
    # 太极贵人
    taiji = TAIJI.get(day_gan, "")
    if taiji and (taiji == year_zhi or taiji == month_zhi or taiji == day_zhi or taiji == hour_zhi):
        shensha_list.append("太极贵人")
    
    # 禄神
    lushen = LUSHEN.get(day_gan, "")
    if lushen and (lushen == year_zhi or lushen == month_zhi or lushen == day_zhi or lushen == hour_zhi):
        shensha_list.append("禄神")
    
    # 羊刃
    yangren = YANGREN.get(day_gan, "")
    if yangren and (yangren == year_zhi or yangren == month_zhi or yangren == day_zhi or yangren == hour_zhi):
        shensha_list.append("羊刃")
    
    # 驿马
    yima = YIMA.get(year_zhi, "")
    if yima:
        shensha_list.append("驿马")
    
    # 桃花
    taohua = TAOHUA.get(year_zhi, "")
    if taohua:
        shensha_list.append("桃花")
    
    # 华盖
    huagai = HUAGAI.get(year_zhi, "")
    if huagai:
        shensha_list.append("华盖")
    
    # 劫煞
    jiesha = JIESHA.get(year_zhi, "")
    if jiesha:
        shensha_list.append("劫煞")
    
    # 灾煞
    zaisha = ZAISHA.get(year_zhi, "")
    if zaisha:
        shensha_list.append("灾煞")
    
    # 孤辰寡宿
    guchen = GUCHEN.get(year_zhi, "")
    if guchen:
        shensha_list.append("孤辰")
    
    guasu_zhu = GUASU_ZHU.get(year_zhi, "")
    if guasu_zhu:
        shensha_list.append("寡宿")
    
    # 亡神
    wangshen = WANGSHEN.get(year_zhi, "")
    if wangshen:
        shensha_list.append("亡神")
    
    # 魁罡
    if day_zhi in KUIGANG:
        shensha_list.append("魁罡")
    
    # 月德贵人
    if YUEDE.get(month_zhi) == day_gan or YUEDE.get(month_zhi) == hour_gan:
        shensha_list.append("月德贵人")
    
    # 天德贵人
    tande = TIANDE.get(month_zhi, "")
    if tande:
        shensha_list.append("天德贵人")
    
    # 红鸾天喜
    hongluan = HONGLUAN.get(year_zhi, "")
    if hongluan and (hongluan == month_zhi or hongluan == day_zhi):
        shensha_list.append("红鸾")
    
    tianxi = TIANXI.get(year_zhi, "")
    if tianxi and (tianxi == month_zhi or tianxi == day_zhi):
        shensha_list.append("天喜")
    
    # 阴差阳错
    day_gz = day_gan + day_zhi
    if day_gz in YINCHA:
        shensha_list.append("阴差")
    if day_gz in YANGCHA:
        shensha_list.append("阳错")
    
    # 八专九丑
    if day_zhi in BAZHUAN:
        shensha_list.append("八专")
    if day_gz in JIUCHOU:
        shensha_list.append("九丑")
    
    # 天罗地网
    if hour_zhi in TIANLUO:
        shensha_list.append("天罗")
    if hour_zhi in DIWANG:
        shensha_list.append("地网")
    
    # 金神
    if hour_zhi in JINSHEN:
        shensha_list.append("金神")
    
    return list(set(shensha_list))


def get_dayun(year_gan, month_zhi, month_gan, day_gan, day_zhi, hour_gan, hour_zhi, start_year, gender="男"):
    """计算大运"""
    year_gan_idx = TIANGAN.index(year_gan) if year_gan in TIANGAN else 0
    direction = 1 if ((gender == "男" and year_gan_idx % 2 == 0) or (gender == "女" and year_gan_idx % 2 != 0)) else -1
    month_zhi_idx = DIZHI.index(month_zhi) if month_zhi in DIZHI else 0
    
    dayuns = []
    gan_idx = month_zhi_idx
    zhi_idx = month_zhi_idx
    for i in range(12):
        gan_idx = (gan_idx + direction) % 10
        zhi_idx = (zhi_idx + direction) % 12
        dayun_year = start_year + i * 10
        dayun_gan = TIANGAN[gan_idx]
        dayun_zhi = DIZHI[zhi_idx]
        
        shensha = calc_pillar_shensha(dayun_gan, dayun_zhi, month_gan, month_zhi, day_gan, day_zhi, hour_gan, hour_zhi, gender)
        
        canggan = ZANGGAN.get(dayun_zhi, [])
        canggan_shishen = get_canggan_shishen(day_gan, canggan)
        xingyun = get_changsheng(day_gan, dayun_zhi)
        zizuo = get_changsheng(year_gan, dayun_zhi)
        kongwang = get_kongwang(dayun_gan, dayun_zhi)
        nayin = NAYIN.get(dayun_gan + dayun_zhi, "")
        
        dayuns.append({
            "大运": f"{dayun_year}-{dayun_year+9}",
            "干支": dayun_gan + dayun_zhi,
            "藏干": canggan,
            "藏干十神": canggan_shishen,
            "星运": xingyun,
            "自坐": zizuo,
            "空亡": kongwang,
            "纳音": nayin,
            "神煞": shensha
        })
    return dayuns

def get_liunian(year_gan, year_zhi, month_gan, month_zhi, day_gan, day_zhi, hour_gan, hour_zhi, start_year, gender="男"):
    """计算流年"""
    liunians = []
    for i in range(10):
        y = start_year + i
        y_gan = TIANGAN[(y - 1984) % 10]
        y_zhi = DIZHI[(DIZHI.index(day_zhi) + i) % 12]
        
        shensha = calc_pillar_shensha(y_gan, y_zhi, month_gan, month_zhi, day_gan, day_zhi, hour_gan, hour_zhi, gender)
        
        canggan = ZANGGAN.get(y_zhi, [])
        canggan_shishen = get_canggan_shishen(day_gan, canggan)
        xingyun = get_changsheng(day_gan, y_zhi)
        zizuo = get_changsheng(year_gan, y_zhi)
        kongwang = get_kongwang(y_gan, y_zhi)
        nayin = NAYIN.get(y_gan + y_zhi, "")
        
        liunians.append({
            "年份": str(y),
            "干支": y_gan + y_zhi,
            "藏干": canggan,
            "藏干十神": canggan_shishen,
            "星运": xingyun,
            "自坐": zizuo,
            "空亡": kongwang,
            "纳音": nayin,
            "神煞": shensha
        })
    return liunians


def get_liu_yue(year, month_gan, month_zhi, day_gan, day_zhi, hour_gan, hour_zhi, gender="男"):
    """获取流月 - 根据年干计算每月干支（含神煞）"""
    year_gan_idx = (year - 1984) % 10
    
    month_start_map = {
        0: 2,  # 甲年起丙寅
        1: 4,  # 乙年起戊寅
        2: 6,  # 丙年起庚寅
        3: 8,  # 丁年起壬寅
        4: 0,  # 戊年起甲寅
        5: 2,  # 己年起丙寅
        6: 4,  # 庚年起戊寅
        7: 6,  # 辛年起庚寅
        8: 8,  # 壬年起壬寅
        9: 0,  # 癸年起甲寅
    }
    
    gan_start_idx = month_start_map[year_gan_idx]
    result = []
    
    for m in range(1, 13):
        gan_idx = (gan_start_idx + m - 1) % 10
        zhi_idx = m % 12
        
        shensha = calc_pillar_shensha(TIANGAN[year_gan_idx], DIZHI[zhi_idx], TIANGAN[gan_idx], DIZHI[zhi_idx], day_gan, day_zhi, hour_gan, hour_zhi, gender)
        
        result.append({
            "month": m,
            "gan": TIANGAN[gan_idx],
            "zhi": DIZHI[zhi_idx],
            "ganzhi": TIANGAN[gan_idx] + DIZHI[zhi_idx],
            "神煞": shensha
        })
    
    return result


def get_liu_ri(year, month, month_gan, month_zhi, day_gan, day_zhi, hour_gan, hour_zhi, gender="男"):
    """获取流日 - 返回该月每日干支（含神煞）"""
    import calendar as cal
    days_in_month = cal.monthrange(year, month)[1]
    
    year_gan_idx = (year - 1984) % 10
    year_zhi_idx = (year - 1984) % 12
    
    result = []
    
    for d in range(1, days_in_month + 1):
        solar = Solar.fromYmd(year, month, d)
        lunar = Lunar.fromSolar(solar)
        
        base_date = datetime(1994, 9, 22)
        base_gan = 7
        base_zhi = 11
        date = datetime(year, month, d)
        days = (date - base_date).days
        day_gan_idx = (base_gan + days) % 10
        day_zhi_idx = (base_zhi + days) % 12
        
        y_gan = TIANGAN[year_gan_idx]
        y_zhi = DIZHI[year_zhi_idx]
        m_gan = TIANGAN[(month_start_map_for_ri(year_gan_idx) + month - 1) % 10]
        
        jieqi = lunar.getJie() or lunar.getQi() or ""
        
        shensha = calc_pillar_shensha(y_gan, y_zhi, m_gan, DIZHI[month % 12], day_gan, day_zhi, hour_gan, hour_zhi, gender)
        
        result.append({
            "day": d,
            "gan": TIANGAN[day_gan_idx],
            "zhi": DIZHI[day_zhi_idx],
            "ganzhi": TIANGAN[day_gan_idx] + DIZHI[day_zhi_idx],
            "lunar": f"{lunar.getMonth()}月{lunar.getDay()}日",
            "jieQi": jieqi,
            "神煞": shensha
        })
    
    return result


def get_liu_shi(year, month, day, month_gan, month_zhi, day_gan, day_zhi, hour_gan, hour_zhi, gender="男"):
    """获取流时 - 返回该日12时辰干支（含神煞）"""
    base_date = datetime(1994, 9, 22)
    base_gan = 7
    base_zhi = 11
    date = datetime(year, month, day)
    days = (date - base_date).days
    day_gan_idx = (base_gan + days) % 10
    
    year_gan_idx = (year - 1984) % 10
    year_zhi_idx = (year - 1984) % 12
    
    hour_start_map = {
        0: 0,  # 甲日起甲子时
        1: 2,  # 乙日起丙子时
        2: 4,  # 丙日起戊子时
        3: 6,  # 丁日起庚子时
        4: 8,  # 戊日起壬子时
        5: 0,  # 己日起甲子时
        6: 2,  # 庚日起丙子时
        7: 4,  # 辛日起戊子时
        8: 6,  # 壬日起庚子时
        9: 8,  # 癸日起壬子时
    }
    
    gan_start_idx = hour_start_map[day_gan_idx]
    shichen_names = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]
    
    y_gan = TIANGAN[year_gan_idx]
    y_zhi = DIZHI[year_zhi_idx]
    
    result = []
    
    for i, zhi in enumerate(shichen_names):
        gan_idx = (gan_start_idx + i) % 10
        
        shensha = calc_pillar_shensha(y_gan, y_zhi, month_gan, month_zhi, TIANGAN[day_gan_idx], zhi, hour_gan, hour_zhi, gender)
        
        result.append({
            "shichen": i + 1,
            "shichenName": shichen_names[i],
            "gan": TIANGAN[gan_idx],
            "zhi": zhi,
            "ganzhi": TIANGAN[gan_idx] + zhi,
            "神煞": shensha
        })
    
    return result


def month_start_map_for_ri(year_gan_idx):
    """获取五虎遁起月干索引"""
    return {0: 2, 1: 4, 2: 6, 3: 8, 4: 0, 5: 2, 6: 4, 7: 6, 8: 8, 9: 0}.get(year_gan_idx, 2)


def analyze_bazi_full(year, month, day, hour, minute=0, lunar=False, leap=False, gender="男", dayun_idx=0, liuNianYear=None, liuYueMonth=None, liuRiDay=None):
    if lunar:
        month_ = month * -1 if leap else month
        lunar_obj = Lunar.fromYmdHms(year, month_, day, hour, 0, 0)
    else:
        solar = Solar(year, month, day, hour, 0, 0)
        lunar_obj = Lunar.fromSolar(solar)
    
    ba = lunar_obj.getEightChar()
    year_gan = ba.getYearGan()
    year_zhi = ba.getYearZhi()
    month_gan = ba.getMonthGan()
    month_zhi = ba.getMonthZhi()
    day_gan = ba.getDayGan()
    day_zhi = ba.getDayZhi()
    time_gan = ba.getTimeGan()
    time_zhi = ba.getTimeZhi()
    
    gz_list = [year_gan+year_zhi, month_gan+month_zhi, day_gan+day_zhi, time_gan+time_zhi]
    
    # 获取空亡（使用lunar_python库方法）
    year_kongw = ba.getYearXunKong()
    month_kongw = ba.getMonthXunKong()
    day_kongw = ba.getDayXunKong()
    hour_kongw = ba.getTimeXunKong()
    
    # 获取藏干（使用lunar_python库方法）
    year_canggan = list(ba.getYearHideGan() or [])
    month_canggan = list(ba.getMonthHideGan() or [])
    day_canggan = list(ba.getDayHideGan() or [])
    hour_canggan = list(ba.getTimeHideGan() or [])
    
    # 获取藏干十神
    year_canggan_shishen = get_canggan_shishen(day_gan, year_canggan)
    month_canggan_shishen = get_canggan_shishen(day_gan, month_canggan)
    day_canggan_shishen = get_canggan_shishen(day_gan, day_canggan)
    hour_canggan_shishen = get_canggan_shishen(day_gan, hour_canggan)
    
    zhis = [year_zhi, month_zhi, day_zhi, time_zhi]
    zhi_relations = []
    for i in range(4):
        for j in range(i+1, 4):
            rel = get_zhi_relation(zhis[i], zhis[j])
            if rel != ["无"]: zhi_relations.append(f"{zhis[i]}{zhis[j]}:{rel[0]}")
    
    gans = [year_gan, month_gan, day_gan, time_gan]
    gan_ke_list = []
    for i in range(4):
        for j in range(i+1, 4):
            ke = get_gan_ke(gans[i], gans[j])
            if ke != "无": gan_ke_list.append(f"{gans[i]}{gans[j]}:{ke}")
    
    result = {
        "basicInfo": {"solar": f"{year}-{month:02d}-{day:02d} {hour:02d}:00", "lunar": f"{lunar_obj.getYear()}年{abs(lunar_obj.getMonth())}月{lunar_obj.getDay()}日 {hour:02d}时", "gender": "乾造" if gender == "男" else "坤造"},
        "fourPillars": {
            "year": {"ganzhi": year_gan+year_zhi, "gan": year_gan, "zhi": year_zhi, "nayin": NAYIN.get(year_gan+year_zhi, ""), "yearCanggan": year_canggan, "yearKongw": year_kongw},
            "month": {"ganzhi": month_gan+month_zhi, "gan": month_gan, "zhi": month_zhi, "nayin": NAYIN.get(month_gan+month_zhi, ""), "monthCanggan": month_canggan, "monthKongw": month_kongw},
            "day": {"ganzhi": day_gan+day_zhi, "gan": day_gan, "zhi": day_zhi, "nayin": NAYIN.get(day_gan+day_zhi, ""), "dayCanggan": day_canggan, "dayKongw": day_kongw},
            "hour": {"ganzhi": time_gan+time_zhi, "gan": time_gan, "zhi": time_zhi, "nayin": NAYIN.get(time_gan+time_zhi, ""), "hourCanggan": hour_canggan, "hourKongw": hour_kongw}
        },
        "wuxing": get_wuxing_strength(gz_list),
        "shishen": {
            "yearGanShishen": SHISHEN.get(day_gan, {}).get(year_gan, ""),
            "monthGanShishen": SHISHEN.get(day_gan, {}).get(month_gan, ""),
            "dayGan": "日主",
            "hourGanShishen": SHISHEN.get(day_gan, {}).get(time_gan, ""),
            "yearZhiCangganShishen": year_canggan_shishen,
            "monthZhiCangganShishen": month_canggan_shishen,
            "dayZhiCangganShishen": day_canggan_shishen,
            "hourZhiCangganShishen": hour_canggan_shishen
        },
        "zhiAnalysis": {"yearZhiCanggan": year_canggan, "monthZhiCanggan": month_canggan, "dayZhiCanggan": day_canggan, "hourZhiCanggan": hour_canggan},
        "changsheng": get_day_changsheng(day_gan, day_zhi, year_zhi, month_zhi, time_zhi, year_gan, month_gan, time_gan),
        "shensha": {
            "列表": analyze_shenxian(year_gan, year_zhi, month_gan, month_zhi, day_gan, day_zhi, time_gan, time_zhi, gender),
            "详情": analyze_shensha_detail(year_gan, year_zhi, month_gan, month_zhi, day_gan, day_zhi, time_gan, time_zhi, gender),
            "按柱分组": analyze_shensha_by_zhu(year_gan, year_zhi, month_gan, month_zhi, day_gan, day_zhi, time_gan, time_zhi, gender)
        },
        "chongHeXingHai": zhi_relations if zhi_relations else ["无"],
        "ganXiangKe": gan_ke_list if gan_ke_list else ["无"],
        "mingGong": get_ming_gong(month_zhi, day_zhi, time_zhi),
        "taiYuan": ZANGGAN.get(month_zhi, [""])[0] if month_zhi in ZANGGAN else "",
        "shenGong": DIZHI[(DIZHI.index(month_zhi) + 2) % 12] if month_zhi in DIZHI else "",
        "tiaoHou": TIAOHOU.get(day_gan, {}).get(month_zhi, ""),
        "qiYun": get_qiyun_info(year, month, day, hour, minute or 0, day_gan, gender),
    }
    
    qiYunAgeStr = result["qiYun"]["起运年龄"]
    qiYunAgeMatch = qiYunAgeStr and __import__('re').search(r'(\d+)岁(\d+)月', qiYunAgeStr)
    qiYunAgeYears = int(qiYunAgeMatch.group(1)) if qiYunAgeMatch else 0
    qiYunAgeMonths = int(qiYunAgeMatch.group(2)) if qiYunAgeMatch else 0
    dayun_start_year = year + qiYunAgeYears + (1 if qiYunAgeMonths > 0 else 0)
    
    result["daYun"] = get_dayun(year_gan, month_zhi, month_gan, day_gan, day_zhi, time_gan, time_zhi, dayun_start_year, gender)
    result["liuNian"] = get_liunian(year_gan, year_zhi, month_gan, month_zhi, day_gan, day_zhi, time_gan, time_zhi, dayun_start_year + dayun_idx * 10, gender) if dayun_idx > 0 else get_liunian(year_gan, year_zhi, month_gan, month_zhi, day_gan, day_zhi, time_gan, time_zhi, year, gender)
    
    result["liuYue"] = get_liu_yue(liuNianYear or year, month_gan, month_zhi, day_gan, day_zhi, time_gan, time_zhi, gender)
    result["liuShi"] = get_liu_shi(liuNianYear or year, liuYueMonth or month, liuRiDay or day, month_gan, month_zhi, day_gan, day_zhi, time_gan, time_zhi, gender) if (liuNianYear or year) and (liuYueMonth or month) else []
    result["liuRi"] = get_liu_ri(liuNianYear or year, liuYueMonth or month, month_gan, month_zhi, day_gan, day_zhi, time_gan, time_zhi, gender) if (liuNianYear or year) and (liuYueMonth or month) else []
    result["xiaoYun"] = get_xiaoyun(year, month, day, hour, time_gan, time_zhi, year_gan, gender, count=qiYunAgeYears)
    result["qiYunAgeYears"] = qiYunAgeYears
    return result

async def handle_bazi_full(request):
    try:
        if request.method == "POST":
            data = await request.json()
            year = int(data.get("year", datetime.now().year))
            month = int(data.get("month", datetime.now().month))
            day = int(data.get("day", datetime.now().day))
            hour = int(data.get("hour", datetime.now().hour))
            minute = int(data.get("minute", 0))
            gender = data.get("gender", "男")
            dayun_idx = int(data.get("dayun", 0))
            lunar = data.get("lunar", False)
            leap = data.get("leap", False)
            liuNianYear = int(data["liuNianYear"]) if data.get("liuNianYear") else None
            liuYueMonth = int(data["liuYueMonth"]) if data.get("liuYueMonth") else None
            liuRiDay = int(data["liuRiDay"]) if data.get("liuRiDay") else None
        else:
            year = int(request.query.get("year", datetime.now().year))
            month = int(request.query.get("month", datetime.now().month))
            day = int(request.query.get("day", datetime.now().day))
            hour = int(request.query.get("hour", datetime.now().hour))
            minute = int(request.query.get("minute", "0"))
            gender = request.query.get("gender", "男")
            dayun_idx = int(request.query.get("dayun", "0"))
            lunar = request.query.get("lunar", "false").lower() == "true"
            leap = request.query.get("leap", "false").lower() == "true"
            liuNianYearStr = request.query.get("liuNianYear")
            liuNianYear = int(liuNianYearStr) if liuNianYearStr else None
            liuYueMonthStr = request.query.get("liuYueMonth")
            liuYueMonth = int(liuYueMonthStr) if liuYueMonthStr else None
            liuRiDayStr = request.query.get("liuRiDay")
            liuRiDay = int(liuRiDayStr) if liuRiDayStr else None
        
        result = analyze_bazi_full(year, month, day, hour, minute=minute, lunar=lunar, leap=leap, gender=gender, dayun_idx=dayun_idx, liuNianYear=liuNianYear, liuYueMonth=liuYueMonth, liuRiDay=liuRiDay)
        return web.json_response({"success": True, "data": result})
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=400)


async def handle_bazi_shensha(request):
    try:
        year = int(request.query.get("year", datetime.now().year))
        month = int(request.query.get("month", datetime.now().month))
        day = int(request.query.get("day", datetime.now().day))
        hour = int(request.query.get("hour", datetime.now().hour))
        gender = request.query.get("gender", "男")
        lunar = request.query.get("lunar", "false").lower() == "true"
        leap = request.query.get("leap", "false").lower() == "true"
        
        if lunar:
            month_ = month * -1 if leap else month
            lunar_obj = Lunar.fromYmdHms(year, month_, day, hour, 0, 0)
        else:
            solar = Solar(year, month, day, hour, 0, 0)
            lunar_obj = Lunar.fromSolar(solar)
        
        ba = lunar_obj.getEightChar()
        year_gan = ba.getYearGan()
        year_zhi = ba.getYearZhi()
        month_gan = ba.getMonthGan()
        month_zhi = ba.getMonthZhi()
        day_gan = ba.getDayGan()
        day_zhi = ba.getDayZhi()
        time_gan = ba.getTimeGan()
        time_zhi = ba.getTimeZhi()
        
        result = {
            "四柱": {
                "年柱": year_gan + year_zhi,
                "月柱": month_gan + month_zhi,
                "日柱": day_gan + day_zhi,
                "时柱": time_gan + time_zhi
            },
            "神煞列表": analyze_shenxian(year_gan, year_zhi, month_gan, month_zhi, day_gan, day_zhi, time_gan, time_zhi, gender),
            "神煞详情": analyze_shensha_detail(year_gan, year_zhi, month_gan, month_zhi, day_gan, day_zhi, time_gan, time_zhi, gender)
        }
        return web.json_response({"success": True, "data": result})
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=400)


async def handle_bazi(request):
    try:
        year = int(request.query.get("year", datetime.now().year))
        month = int(request.query.get("month", datetime.now().month))
        day = int(request.query.get("day", datetime.now().day))
        hour = int(request.query.get("hour", datetime.now().hour))
        result = analyze_bazi_full(year, month, day, hour)
        return web.json_response({"success": True, "data": {
            "solar": result["basicInfo"]["solar"], "lunar": result["basicInfo"]["lunar"],
            "yearGanzhi": result["fourPillars"]["year"]["ganzhi"], "monthGanzhi": result["fourPillars"]["month"]["ganzhi"],
            "dayGanzhi": result["fourPillars"]["day"]["ganzhi"], "hourGanzhi": result["fourPillars"]["hour"]["ganzhi"],
            "detail": {"yearGan": result["fourPillars"]["year"]["gan"], "yearZhi": result["fourPillars"]["year"]["zhi"],
                    "monthGan": result["fourPillars"]["month"]["gan"], "monthZhi": result["fourPillars"]["month"]["zhi"],
                    "dayGan": result["fourPillars"]["day"]["gan"], "dayZhi": result["fourPillars"]["day"]["zhi"],
                    "hourGan": result["fourPillars"]["hour"]["gan"], "hourZhi": result["fourPillars"]["hour"]["zhi"]}
        }})
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=400)
