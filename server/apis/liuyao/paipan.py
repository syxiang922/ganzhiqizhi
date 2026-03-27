#!/usr/bin/env python3
"""
六爻排盘API - 英文字段版
使用lunar_python库计算干支
"""

import sys
import os
import datetime

# 导入 guagong 模块（同包内相对导入）
try:
    from . import guagong
except ImportError:
    guagong = None


from lunar_python import Lunar, Solar

# 八卦宫位纳甲数据
HEXAGRAM_EARTHLY_BRANCH = {
    "乾宫": ["子", "寅", "辰", "午", "申", "戌"],
    "坤宫": ["未", "巳", "卯", "丑", "亥", "酉"],
    "震宫": ["子", "寅", "辰", "午", "申", "戌"],
    "巽宫": ["丑", "亥", "酉", "未", "巳", "卯"],
    "坎宫": ["寅", "辰", "午", "申", "戌", "子"],
    "离宫": ["卯", "丑", "亥", "酉", "未", "巳"],
    "艮宫": ["辰", "午", "申", "戌", "子", "寅"],
    "兑宫": ["巳", "卯", "丑", "亥", "酉", "未"]
}

# 纳甲表 - 宫位对应爻的天干（正确的六爻纳甲）
# 格式：[初爻, 二爻, 三爻, 四爻, 五爻, 上爻]
NAJIA = {
    "乾宫": ["甲", "甲", "甲", "壬", "壬", "壬"],  # 甲子、甲寅、甲辰、壬午、壬申、壬戌
    "坤宫": ["乙", "乙", "乙", "癸", "癸", "癸"],  # 乙未、乙巳、乙卯、癸丑、癸亥、癸酉
    "震宫": ["庚", "庚", "庚", "戊", "戊", "戊"],  # 庚子、庚寅、庚辰、戊午、戊申、戊戌
    "巽宫": ["辛", "辛", "辛", "己", "己", "己"],  # 辛丑、辛亥、辛酉、己未、己巳、己卯
    "坎宫": ["戊", "戊", "戊", "丙", "丙", "丙"],  # 戊寅、戊辰、戊午、丙申、丙戌、丙子
    "离宫": ["己", "己", "己", "丁", "丁", "丁"],  # 己卯、己丑、己亥、丁酉、丁未、丁巳
    "艮宫": ["丙", "丙", "丙", "庚", "庚", "庚"],  # 丙辰、丙午、丙申、庚戌、庚子、庚寅
    "兑宫": ["丁", "丁", "丁", "辛", "辛", "辛"]   # 丁巳、丁卯、丁丑、辛亥、癸酉、癸未
}

# 宫位五行
GONG_WUXING = {
    "乾宫": "金", "坤宫": "土",
    "震宫": "木", "巽宫": "木",
    "坎宫": "水", "离宫": "火",
    "艮宫": "土", "兑宫": "金"
}

# 爻位名称
YAO_NAMES = ["初爻", "二爻", "三爻", "四爻", "五爻", "上爻"]

# 爻类型
LINE_TYPES = {1: "少阴", 2: "少阳", 3: "老阳(动)", 4: "老阴(动)"}
LINE_TYPES_EN = {1: "少阴", 2: "少阳", 3: "老阳(动)", 4: "老阴(动)"}

# 六兽
LIUSHOU = ["青龙", "朱雀", "勾陈", "螣蛇", "白虎", "玄武"]

# 地支五行
BRANCH_WUXING = {
    "子": "水", "丑": "土", "寅": "木", "卯": "木",
    "辰": "土", "巳": "火", "午": "火", "未": "土",
    "申": "金", "酉": "金", "戌": "土", "亥": "水"
}

GAN_ORDER = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"]
ZHI_ORDER = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]

# 五行对应关系 - 我生者为子孙，生我者为父母，我克者为妻财，克我者为官鬼，同我者为兄弟
WUXING_RELATIONS = {
    "木": {"生我": "水", "我生": "火", "克我": "金", "我克": "土", "同我": "木"},
    "火": {"生我": "木", "我生": "土", "克我": "水", "我克": "金", "同我": "火"},
    "土": {"生我": "火", "我生": "金", "克我": "木", "我克": "水", "同我": "土"},
    "金": {"生我": "土", "我生": "水", "克我": "火", "我克": "木", "同我": "金"},
    "水": {"生我": "金", "我生": "木", "克我": "土", "我克": "火", "同我": "水"}
}

# 六亲映射
LIUQIN_MAP = {
    "生我": "父母",
    "我生": "子孙",
    "克我": "官鬼",
    "我克": "妻财",
    "同我": "兄弟"
}

XUN_KONG = {
    "甲子": ["戌", "亥"], "甲戌": ["申", "酉"], "甲申": ["午", "未"],
    "甲午": ["辰", "巳"], "甲辰": ["寅", "卯"], "甲寅": ["子", "丑"]
}

def get_hour_gan(hour):
    """计算时干 - 五鼠遁
    甲己还生甲，乙庚丙作初，丙辛从戊起，丁壬庚子居，戊癸何方发，壬子是真途
    """
    # 日干对应的子时天干：甲己起甲，乙庚起丙，丙辛起戊，丁壬起庚，戊癸起壬
    return ""

def get_year_gan(year):
    """计算年干 - 五虎遁
    甲己之年丙作首，乙庚之年戊为头，丙辛必定寻庚起，丁壬壬位顺行流，戊癸之年何方发，甲寅之上好追求
    """
    # 年干 = (年号 - 4) % 10，0=甲，1=乙，...
    gan_index = (year - 4) % 10
    return GAN_ORDER[gan_index]

def get_month_gan(year, month):
    """计算月干 - 五鬼遁
    甲己之年丙作首，乙庚之年戊为头，丙辛之年庚寅上，丁壬壬位顺行流，戊癸之年何方发，甲寅之上好追求
    """
    # 月干 = (年干序号 * 2 + 月份) % 10
    year_gan_idx = (year - 4) % 10
    gan_index = (year_gan_idx * 2 + month) % 10
    return GAN_ORDER[gan_index]

def get_hour_gan_by_day(day_gan, hour_zhi):
    """根据日干和时支计算时干 - 五鼠遁
    甲己还生甲，乙庚丙作初，丙辛从戊起，丁壬庚子居，戊癸何方发，壬子是真途
    """
    # 日干对应子时的天干索引
    day_gan_idx = GAN_ORDER.index(day_gan)
    hour_zhi_idx = ZHI_ORDER.index(hour_zhi)
    
    # 时干索引 = (日干索引 * 2 + 时支索引) % 10
    gan_index = (day_gan_idx * 2 + hour_zhi_idx) % 10
    return GAN_ORDER[gan_index]

def get_day_stem(year, month, day):
    base_date = datetime.date(1900, 1, 1)
    target_date = datetime.date(year, month, day)
    delta_days = (target_date - base_date).days
    base_gan_index = 6
    gan_index = (base_gan_index + delta_days) % 10
    return GAN_ORDER[gan_index]

def get_xunkong_for_ganzhi(gan, zhi):
    """计算指定干支的旬空"""
    gan_idx = GAN_ORDER.index(gan)
    zhi_idx = ZHI_ORDER.index(zhi)
    
    # 六十甲子中，每个旬有10个干支组合
    # 旬首地支依次为子(0)、戌(10)、申(8)、午(6)、辰(4)、寅(2)
    xun_shou_zhi = [0, 10, 8, 6, 4, 2]
    
    for start_zhi in xun_shou_zhi:
        for j in range(10):
            cur_gan_idx = j % 10
            cur_zhi_idx = (start_zhi + j) % 12
            
            if cur_gan_idx == gan_idx and cur_zhi_idx == zhi_idx:
                kong1 = (start_zhi + 10) % 12
                kong2 = (start_zhi + 11) % 12
                return [ZHI_ORDER[kong1], ZHI_ORDER[kong2]]
    
    return ["", ""]

def get_xunkong(day_ganzhi):
    """计算日柱旬空（兼容旧接口）"""
    return get_xunkong_for_ganzhi(day_ganzhi[0], day_ganzhi[1])

def get_xunkong_for_zhi(zhi, day_ganzhi):
    """计算指定地支的旬空"""
    xk = get_xunkong(day_ganzhi)
    if zhi in xk:
        return zhi
    return ""

def get_liushou_order(day_zhi):
    idx = ZHI_ORDER.index(day_zhi)
    return LIUSHOU[idx % 6:6] + LIUSHOU[:idx % 6]

def get_wuxing(gan_or_zhi):
    wuxing_map = {
        "甲": "木", "乙": "木", "丙": "火", "丁": "火",
        "戊": "土", "己": "土", "庚": "金", "辛": "金",
        "壬": "水", "癸": "水"
    }
    wuxing_map.update(BRANCH_WUXING)
    return wuxing_map.get(gan_or_zhi, "")

def get_liuqin(zhi, gong):
    """计算六亲 - 《卜筮正宗》法则
    
    核心：以本宫五行为"我"，用**地支五行**判断
    - 生我者 → 父母
    - 克我者 → 官鬼
    - 同我者 → 兄弟
    - 我克者 → 妻财
    - 我生者 → 子孙
    """
    palace_wuxing = GONG_WUXING.get(gong, "")
    zhi_wuxing = get_wuxing(zhi)  # 用地支的五行
    
    if not palace_wuxing or not zhi_wuxing:
        return ""
    
    # 五行木火土金水索引：0,1,2,3,4
    wuxing = ["木", "火", "土", "金", "水"]
    
    try:
        p_idx = wuxing.index(palace_wuxing)
        z_idx = wuxing.index(zhi_wuxing)
    except ValueError:
        return ""
    
    # 宫同支 = 兄弟
    if p_idx == z_idx:
        return "兄弟"
    
    # 宫生支 = 父母 (土->金, 金->水, 水->木, 木->火, 火->土)
    if (p_idx + 1) % 5 == z_idx:
        return "父母"
    # 宫克支 = 官鬼 (土->水, 水->火, 火->金, 金->木, 木->土)
    if (p_idx + 2) % 5 == z_idx or (p_idx - 2 + 5) % 5 == z_idx:
        return "官鬼"
    # 支生宫 = 子孙
    if (z_idx + 1) % 5 == p_idx:
        return "子孙"
    # 支克宫 = 妻财
    if (z_idx + 2) % 5 == p_idx or (z_idx - 2 + 5) % 5 == p_idx:
        return "妻财"
    
    return "兄弟"

def analyze_liuyao(hexagram, year, month, day, hour, reason=""):
    """六爻分析 - 英文字段 - 使用lunar_python"""
    
    # 使用lunar_python计算干支（与八字API一致）
    solar = Solar.fromYmdHms(year, month, day, hour, 0, 0)
    lunar_obj = solar.getLunar()
    ba = lunar_obj.getEightChar()
    
    # 年干支、月干支、日干支、时干支
    year_gan = ba.getYearGan()
    year_zhi = ba.getYearZhi()
    month_gan = ba.getMonthGan()
    month_zhi = ba.getMonthZhi()
    day_gan = ba.getDayGan()
    day_zhi = ba.getDayZhi()
    hour_gan = ba.getTimeGan()
    hour_zhi = ba.getTimeZhi()
    
    day_ganzhi = day_gan + day_zhi
    
    # 旬空（用八字库的计算）
    xunkong_list = lunar_obj.getDayXunKong()
    xunkong = list(xunkong_list) if xunkong_list else []
    
    # 各柱旬空 - 分别计算年、月、日、时的旬空
    year_ganzhi = year_gan + year_zhi
    month_ganzhi = month_gan + month_zhi
    day_ganzhi = day_gan + day_zhi
    hour_ganzhi = hour_gan + hour_zhi
    
    year_xunkong_list = get_xunkong_for_ganzhi(year_gan, year_zhi)
    month_xunkong_list = get_xunkong_for_ganzhi(month_gan, month_zhi)
    day_xunkong_list = get_xunkong_for_ganzhi(day_gan, day_zhi)
    hour_xunkong_list = get_xunkong_for_ganzhi(hour_gan, hour_zhi)
    
    year_xunkong = "".join(year_xunkong_list) if year_xunkong_list else ""
    month_xunkong = "".join(month_xunkong_list) if month_xunkong_list else ""
    day_xunkong = "".join(day_xunkong_list) if day_xunkong_list else ""
    hour_xunkong = "".join(hour_xunkong_list) if hour_xunkong_list else ""
    
    # 本卦信息
    original_info = guagong.get_hexagram_palace(hexagram)
    ben_gua_name = original_info["卦名"]
    ben_gua_gong = original_info["宫名"]
    ben_gua_branch = HEXAGRAM_EARTHLY_BRANCH[ben_gua_gong]
    ben_gua_najia = NAJIA[ben_gua_gong]
    
    # 世应
    shi_idx = original_info["世爻索引"]
    ying_idx = original_info["应爻索引"]
    
    # 变卦
    has_moving = any(x in [3, 4] for x in hexagram)
    bian_gua = None
    bian_gua_name = ""
    bian_gua_gong = ""
    bian_gua_branch = []
    bian_gua_najia = []
    if has_moving:
        bian_gua = []
        for i, x in enumerate(hexagram):
            if x == 3:
                bian_gua.append(4)
            elif x == 4:
                bian_gua.append(3)
            else:
                bian_gua.append(x)
        bian_info = guagong.get_hexagram_palace(bian_gua)
        bian_gua_name = bian_info["卦名"]
        bian_gua_gong = bian_info["宫名"]
        bian_gua_branch = HEXAGRAM_EARTHLY_BRANCH.get(bian_gua_gong, [])
        bian_gua_najia = NAJIA.get(bian_gua_gong, [])
    
    # 六兽
    liushou = get_liushou_order(day_zhi)
    
    # 构建爻列表
    yao_list = []
    for i in range(6):
        yao_type = hexagram[i]
        is_moving = yao_type in [3, 4]
        zhi = ben_gua_branch[i]
        najia = ben_gua_najia[i]
        wuxing = get_wuxing(zhi)
        liushou_name = liushou[i]
        liuqin = get_liuqin(zhi, ben_gua_gong)
        
        yao_list.append({
            "position": YAO_NAMES[i],
            "type": LINE_TYPES_EN[yao_type],
            "zhi": zhi,
            "gan": najia,
            "wuxing": wuxing,
            "liushou": liushou_name,
            "liuqin": liuqin,
            "moving": is_moving
        })
    
    # 构建变卦爻列表
    bian_yao_list = []
    if has_moving and bian_gua:
        bian_liushou = get_liushou_order(day_zhi)
        for i in range(6):
            yao_type = bian_gua[i]
            zhi = bian_gua_branch[i]
            najia = bian_gua_najia[i]
            wuxing = get_wuxing(zhi)
            liushou_name = bian_liushou[i]
            liuqin = get_liuqin(zhi, bian_gua_gong)
            
            bian_yao_list.append({
                "position": YAO_NAMES[i],
                "type": LINE_TYPES_EN[yao_type],
                "zhi": zhi,
                "gan": najia,
                "wuxing": wuxing,
                "liushou": liushou_name,
                "liuqin": liuqin
            })
    
    # 动爻列表
    moving_yaos = [YAO_NAMES[i] for i, x in enumerate(hexagram) if x in [3, 4]]
    
    # 生成64卦图片组合 (yin/yang图片路径)
    def get_yao_images(hexagram_list):
        """将爻转换为图片路径 - 1=少阴, 2=少阳, 3=老阳, 4=老阴"""
        images = []
        for yao_type in hexagram_list:
            if yao_type in [2, 3]:  # 少阳、老阳 = 阳爻
                images.append("yang")
            else:  # 少阴、老阴 = 阴爻
                images.append("yin")
        return images
    
    ben_yao_images = get_yao_images(hexagram)
    bian_yao_images = get_yao_images(bian_gua) if has_moving else []
    
    result = {
        "basicInfo": {
            "solar": f"{year}-{month:02d}-{day:02d} {hour:02d}:00",
            "yearGan": year_gan,
            "yearZhi": year_zhi,
            "monthGan": month_gan,
            "monthZhi": month_zhi,
            "dayGan": day_gan,
            "dayZhi": day_zhi,
            "dayGanzhi": day_ganzhi,
            "hourGan": hour_gan,
            "hourZhi": hour_zhi,
            "xunkong": xunkong,  # 今日旬空：[戌, 亥]
            "yearXunkong": year_xunkong,
            "monthXunkong": month_xunkong,
            "dayXunkong": day_xunkong,
            "hourXunkong": hour_xunkong,
            "reason": reason
        },
        "benGua": {
            "name": ben_gua_name,
            "gong": ben_gua_gong,
            "shiYao": YAO_NAMES[shi_idx],
            "yingYao": YAO_NAMES[ying_idx],
            "yaoList": yao_list,
            "yaoImages": ben_yao_images  # 图片组合: ["yang","yin","yang",...]
        },
        "bianGua": {
            "name": bian_gua_name,
            "gong": bian_gua_gong,
            "yaoList": bian_yao_list,
            "yaoImages": bian_yao_images
        } if has_moving else {"name": "", "gong": "", "yaoList": [], "yaoImages": []},
        "movingYao": moving_yaos
    }
    
    return result

def random_hexagram():
    """随机生成一卦"""
    import random
    return [random.choice([1, 2, 3, 4]) for _ in range(6)]

# API框架
from aiohttp import web

async def handle_liuyao(request):
    """六爻排盘API"""
    try:
        year = int(request.query.get("year", datetime.datetime.now().year))
        month = int(request.query.get("month", datetime.datetime.now().month))
        day = int(request.query.get("day", datetime.datetime.now().day))
        hour = int(request.query.get("hour", datetime.datetime.now().hour))
        reason = request.query.get("reason", "")
        
        # 支持指定卦象或随机生成
        hexagram_str = request.query.get("hexagram", "")
        if hexagram_str:
            hexagram = [int(x) for x in hexagram_str.split(",")]
            if len(hexagram) != 6:
                return web.json_response({"success": False, "error": "需要6个数字"}, status=400)
        else:
            hexagram = random_hexagram()
        
        result = analyze_liuyao(hexagram, year, month, day, hour, reason)
        return web.json_response({"success": True, "data": result})
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=400)
