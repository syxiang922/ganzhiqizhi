#!/usr/bin/env python3
"""
梅花易数排盘API模块
"""

import sys
import os
import datetime
import random
import requests
from aiohttp import web

# 导入 guagong 模块（从同级的 liuyao 包导入）
try:
    from ..liuyao import guagong
except ImportError:
    guagong = None


# 八卦名称
GUANAMES = ['乾', '兑', '离', '震', '巽', '坎', '艮', '坤']

# 先天八卦数
XIANTIAN_BAGUA = {
    1: '乾', 2: '兑', 3: '离', 4: '震',
    5: '巽', 6: '坎', 7: '艮', 8: '坤'
}

# 先天八卦三爻表示（从下往上：初爻、二爻、三爻）
# 0=阳爻，1=阴爻
BAGUA_3YAO = {
    1: (0, 0, 0),  # 乾
    2: (0, 0, 1),  # 兑
    3: (0, 1, 0),  # 离
    4: (0, 1, 1),  # 震
    5: (1, 0, 0),  # 巽
    6: (1, 0, 1),  # 坎
    7: (1, 1, 0),  # 艮
    8: (1, 1, 1),  # 坤
}


def get_gua_info(num):
    """获取八卦信息"""
    idx = ((num - 1) % 8) + 1
    name = XIANTIAN_BAGUA.get(idx, '乾')
    return {'index': idx - 1, 'name': name, 'num': idx}


def get_gua_by_number(num, divisor):
    """根据数字计算卦/爻 - 小数部分 × 除数"""
    quotient = num / divisor
    fractional_part = quotient - int(quotient)
    result = int(fractional_part * divisor)
    if result == 0:
        return divisor
    return result

def number_to_gua(num1, num2, num3):
    shang_num = get_gua_by_number(num1, 8)
    xia_num = get_gua_by_number(num2, 8)
    dongyao = get_gua_by_number(num3, 6)
    return {
        'shang': get_gua_info(shang_num),
        'xia': get_gua_info(xia_num),
        'dongyao': dongyao
    }


def time_to_gua(year, month, day, hour, minute=0):
    """时间起卦"""
    shang_num = ((year + month + day + hour) % 8) + 1
    xia_num = ((year + month + day + hour + minute) % 8) + 1
    dongyao = ((year + month + day + hour) % 6) + 1
    
    return {
        'shang': get_gua_info(shang_num),
        'xia': get_gua_info(xia_num),
        'dongyao': dongyao
    }
def get_hexagram_by_shang_xia(shang_num, xia_num):
    """根据上下卦获取完整的6爻（从初爻到上爻）"""
    shang_3yao = BAGUA_3YAO.get(shang_num, (1, 1, 1))
    xia_3yao = BAGUA_3YAO.get(xia_num, (0, 0, 0))
    # 下卦是初爻、二爻、三爻，上卦是四爻、五爻、六爻
    return xia_3yao + shang_3yao


def analyze_meihua(hexagram_info, year, month, day, hour, reason, method):
    """分析梅花易数结果"""
    shang_num = hexagram_info['shang']['num']
    xia_num = hexagram_info['xia']['num']
    dongyao = hexagram_info['dongyao']
    
    # 计算本卦
    hexagram_6yao = get_hexagram_by_shang_xia(shang_num, xia_num)
    if guagong and hasattr(guagong, 'GUA64_DATA') and hexagram_6yao in guagong.GUA64_DATA:
        ben_gua = guagong.GUA64_DATA[hexagram_6yao]
        # 计算互卦
        hu_yao = (hexagram_6yao[1], hexagram_6yao[2], hexagram_6yao[3],
                  hexagram_6yao[2], hexagram_6yao[3], hexagram_6yao[4])
        if hu_yao in guagong.GUA64_DATA:
            hu_gua = guagong.GUA64_DATA[hu_yao]
        else:
            hu_gua = {'卦名': '未计算', '宫名': '未知'}
        # 计算变卦
        bian_yao_list = list(hexagram_6yao)
        if 0 <= dongyao - 1 < 6:
            bian_yao_list[dongyao - 1] = 1 - bian_yao_list[dongyao - 1]
        bian_gua_key = tuple(bian_yao_list)
        if bian_gua_key in guagong.GUA64_DATA:
            bian_gua = guagong.GUA64_DATA[bian_gua_key]
        else:
            bian_gua = {'卦名': '未计算', '宫名': '未知'}
    else:
        ben_gua = {'卦名': '未计算', '宫名': '未知'}
        hu_gua = {'卦名': '未计算', '宫名': '未知'}
        bian_gua = {'卦名': '未计算', '宫名': '未知'}
        hu_yao = (0, 0, 0, 0, 0, 0)
        bian_gua_key = (0, 0, 0, 0, 0, 0)
    
    # 获取干支信息
    try:
        from lunar_python import Lunar, Solar
        solar = Solar.fromYmd(year, month, day)
        lunar = Lunar.fromSolar(solar)
        
        year_gan = lunar.getYearGan()
        year_zhi = lunar.getYearZhi()
        month_gan = lunar.getMonthGan()
        month_zhi = lunar.getMonthZhi()
        day_gan = lunar.getDayGan()
        day_zhi = lunar.getDayZhi()
        hour_gan = lunar.getTimeGan()
        hour_zhi = lunar.getTimeZhi()
        
        def calc_xunkong(gan, zhi):
            TIANGAN = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"]
            DIZHI = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]
            gan_idx = TIANGAN.index(gan) if gan in TIANGAN else 0
            zhi_idx = DIZHI.index(zhi) if zhi in DIZHI else 0
            xun_shou_zhi = [0, 10, 8, 6, 4, 2]
            for start_zhi in xun_shou_zhi:
                for j in range(10):
                    cur_gan_idx = j % 10
                    cur_zhi_idx = (start_zhi + j) % 12
                    if cur_gan_idx == gan_idx and cur_zhi_idx == zhi_idx:
                        kong1 = (start_zhi + 10) % 12
                        kong2 = (start_zhi + 11) % 12
                        return DIZHI[kong1] + DIZHI[kong2]
            return ""
        
        year_xunkong = calc_xunkong(year_gan, year_zhi)
        month_xunkong = calc_xunkong(month_gan, month_zhi)
        day_xunkong = calc_xunkong(day_gan, day_zhi)
        hour_xunkong = calc_xunkong(hour_gan, hour_zhi)
        
        basic_info = {
            "solar": f"{year}-{month:02d}-{day:02d} {hour:02d}:00",
            "nianGan": year_gan,
            "nianZhi": year_zhi,
            "yueGan": month_gan,
            "yueZhi": month_zhi,
            "riGan": day_gan,
            "riZhi": day_zhi,
            "shiGan": hour_gan,
            "shiZhi": hour_zhi,
            "dayGanzhi": lunar.getDayInGanZhi(),
            "shichen": hour_zhi + '时',
            "yearXunkong": year_xunkong,
            "monthXunkong": month_xunkong,
            "dayXunkong": day_xunkong,
            "hourXunkong": hour_xunkong
        }
    except:
        # 如果没有lunar_python，使用简化的干支计算
        basic_info = {
            "solar": f"{year}-{month:02d}-{day:02d} {hour:02d}:00",
            "dayGanzhi": f"未计算",
            "shichen": f"{hour}时",
            "yearXunkong": "",
            "monthXunkong": "",
            "dayXunkong": "",
            "hourXunkong": ""
        }
    
    result = {
        "method": method,
        "reason": reason,
        "basicInfo": basic_info,
        "benGua": {
            "name": ben_gua.get('卦名', '未计算'),
            "gong": ben_gua.get('宫名', '未知'),
            "yaoList": list(hexagram_6yao)
        },
        "huGua": {
            "name": hu_gua.get('卦名', '未计算'),
            "gong": hu_gua.get('宫名', '未知'),
            "yaoList": list(hu_yao)
        },
        "bianGua": {
            "name": bian_gua.get('卦名', '未计算'),
            "gong": bian_gua.get('宫名', '未知'),
            "yaoList": list(bian_gua_key)
        },
        "ti": GUANAMES[shang_num - 1],  # 上卦为体
        "yong": GUANAMES[xia_num - 1],  # 下卦为用
        "dongYao": dongyao,
        "shang": hexagram_info['shang'],
        "xia": hexagram_info['xia']
    }
    
    return result


async def handle_meihua(request):
    """梅花易数排盘API"""
    try:
        method = request.query.get("method", "number")
        reason = request.query.get("reason", "")
        
        year = int(request.query.get("year", datetime.datetime.now().year))
        month = int(request.query.get("month", datetime.datetime.now().month))
        day = int(request.query.get("day", datetime.datetime.now().day))
        hour = int(request.query.get("hour", datetime.datetime.now().hour))
        
        if method == "number":
            num1 = int(request.query.get("num1", 1))
            num2 = int(request.query.get("num2", 1))
            num3 = int(request.query.get("num3", 1))
            hexagram_info = number_to_gua(num1, num2, num3)
            
        elif method == "time":
            hexagram_info = time_to_gua(year, month, day, hour)
            
        elif method == "manual":
            shang = int(request.query.get("shang", 1))
            xia = int(request.query.get("xia", 1))
            dongyao = int(request.query.get("dongyao", 1))
            hexagram_info = {
                'shang': get_gua_info(shang),
                'xia': get_gua_info(xia),
                'dongyao': dongyao
            }
        else:
            return web.json_response({"success": False, "error": "未知方法"})
        
        add_time = request.query.get("addTime", "0") == "1"
        if add_time and guagong:
            try:
                from lunar_python import Lunar, Solar
                solar = Solar.fromYmd(year, month, day)
                lunar = Lunar.fromSolar(solar)
                shichen = lunar.getTimeZhi()
                shichen_map = {'子': 1, '丑': 2, '寅': 3, '卯': 4, '辰': 5, '巳': 6, 
                              '午': 7, '未': 8, '申': 9, '酉': 10, '戌': 11, '亥': 12}
                shichen_num = shichen_map.get(shichen, 1)
                hexagram_info['dongyao'] = ((hexagram_info['dongyao'] + shichen_num - 1) % 6) + 1
            except:
                pass
        
        result = analyze_meihua(hexagram_info, year, month, day, hour, reason, method)
        return web.json_response({"success": True, "data": result})
        
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)})


__all__ = ['handle_meihua']

from prompts import MEIHUA_PROMPT

def format_meihua_response(text):
    import re
    text = re.sub(r'^#{1,6}\s*', '', text, flags=re.MULTILINE)
    text = re.sub(r'\*\*(.*?)\*\*', r'\1', text)
    text = re.sub(r'\*(.*?)\*', r'\1', text)
    text = re.sub(r'__(.*?)__', r'\1', text)
    text = re.sub(r'_(.*?)_', r'\1', text)
    text = re.sub(r'`(.*?)`', r'\1', text)
    text = re.sub(r'^[\-\*]\s+', '', text, flags=re.MULTILINE)
    text = re.sub(r'^\d+\.\s+', '', text, flags=re.MULTILINE)
    text = re.sub(r'^>\s*', '', text, flags=re.MULTILINE)
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text.strip()

async def handle_meihua_ai(request):
    try:
        reason = request.query.get("reason", "占事")
        ti = request.query.get("ti", "")
        yong = request.query.get("yong", "")
        ben_gua = request.query.get("ben_gua", "")
        hu_gua = request.query.get("hu_gua", "")
        bian_gua = request.query.get("bian_gua", "")
        dongyao = request.query.get("dongyao", "")
        year = request.query.get("year", "")
        month = request.query.get("month", "")
        day = request.query.get("day", "")
        hour = request.query.get("hour", "")

        prompt = MEIHUA_PROMPT.format(
            matter=reason,
            ben_gua=ben_gua,
            hu_gua=hu_gua,
            bian_gua=bian_gua,
            dongyao=dongyao,
            ti=ti,
            yong=yong,
            year=year,
            month=month,
            day=day,
            hour=hour
        )

        from apis.liuyao.ai import MAAS_BASE_URL, MODEL_NAME, API_KEY
        url = f"{MAAS_BASE_URL}/v2/chat/completions"
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {API_KEY}'
        }
        data = {
            'model': MODEL_NAME,
            'messages': [{'role': 'user', 'content': prompt}],
            'stream': False,
            'max_tokens': 2000
        }

        resp = requests.post(url, json=data, headers=headers, timeout=60)
        result = resp.json()

        if "choices" in result:
            content = result["choices"][0]["message"]["content"]
            clean_content = format_meihua_response(content)
            return web.json_response({"success": True, "data": {"interpretation": clean_content}})
        return web.json_response({"success": False, "error": str(result)}, status=400)
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=400)

__all__ = ['handle_meihua', 'handle_meihua_ai']
