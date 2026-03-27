#!/usr/bin/env python3
"""
主后端服务 - 整合所有API
六爻归六爻，八字归八字，万年历归万年历，管理端归管理端
"""

import asyncio
import json
import os
import sys
import sqlite3
from datetime import datetime

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
lib_path = os.path.join(project_root, 'Lib')
site_packages = os.path.join(lib_path, 'site-packages')
if lib_path not in sys.path:
    sys.path.insert(0, lib_path)
if site_packages not in sys.path:
    sys.path.insert(0, site_packages)

from aiohttp import web

# ==================== 数据库初始化 ====================
import os
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'liuyao.db')

def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, openid TEXT UNIQUE, nickName TEXT, avatarUrl TEXT, gender INTEGER, birthday TEXT, country TEXT, province TEXT, city TEXT, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
    c.execute('''CREATE TABLE IF NOT EXISTS feedback (id INTEGER PRIMARY KEY, openid TEXT, content TEXT, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
    c.execute('''CREATE TABLE IF NOT EXISTS fortune_records (id INTEGER PRIMARY KEY, openid TEXT, fortuneName TEXT, fortuneEmoji TEXT, fortuneContent TEXT, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
    c.execute('''CREATE TABLE IF NOT EXISTS yaogua_records (id INTEGER PRIMARY KEY, openid TEXT, matter TEXT, guaData TEXT, aiResult TEXT, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
    conn.commit()
    conn.close()

# ==================== 用户相关 ====================

async def handle_user_login(request):
    try:
        data = await request.json()
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("""INSERT OR REPLACE INTO users (openid, nickName, avatarUrl, gender, birthday, country, province, city) 
                     VALUES (?, ?, ?, ?, ?, ?, ?, ?)""", 
                  (data.get("openid",""), data.get("nickName",""), data.get("avatarUrl",""), 
                   data.get("gender",0), data.get("birthday",""), data.get("country",""), 
                   data.get("province",""), data.get("city","")))
        conn.commit()
        conn.close()
        return web.json_response({"success": True})
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=500)

async def handle_user_update(request):
    try:
        data = await request.json()
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        birthday = data.get("birthday", "")
        openid = data.get("openid", "")
        if birthday and openid:
            c.execute("UPDATE users SET birthday = ? WHERE openid = ?", (birthday, openid))
            conn.commit()
        conn.close()
        return web.json_response({"success": True, "message": "更新成功"})
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=500)

async def handle_user_info(request):
    try:
        openid = request.query.get("openid", "")
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("SELECT openid, nickName, avatarUrl, gender, birthday, country, province, city FROM users WHERE openid = ?", (openid,))
        user = c.fetchone()
        conn.close()
        if user:
            return web.json_response({
                "success": True, 
                "user": {
                    "openid": user[0], "nickName": user[1], "avatarUrl": user[2], 
                    "gender": user[3], "birthday": user[4], 
                    "country": user[5], "province": user[6], "city": user[7]
                }
            })
        return web.json_response({"success": True, "user": None})
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=500)

async def handle_fortune_save(request):
    try:
        data = await request.json()
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("INSERT INTO fortune_records (openid, fortuneName, fortuneEmoji, fortuneContent) VALUES (?, ?, ?, ?)", 
                  (data.get("openid",""), data.get("fortuneName",""), data.get("fortuneEmoji",""), data.get("fortuneContent","")))
        conn.commit()
        conn.close()
        return web.json_response({"success": True})
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=500)

async def handle_fortune_rank(request):
    try:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("SELECT fortuneName, fortuneEmoji, COUNT(*) as cnt FROM fortune_records GROUP BY fortuneName ORDER BY cnt DESC")
        records = c.fetchall()
        conn.close()
        return web.json_response({"success": True, "list": [{"name":r[0],"emoji":r[1],"count":r[2]} for r in records]})
    except Exception as e:
        return web.json_response({"success": False, "list": []})

async def handle_fortune_history(request):
    """获取用户算命历史记录"""
    try:
        openid = request.query.get("openid", "")
        record_type = request.query.get("type", "fortune")
        
        if not openid:
            return web.json_response({"success": False, "error": "缺少openid参数"}, status=400)
        
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        
        if record_type == "fortune":
            c.execute("SELECT id, fortuneName, fortuneEmoji, fortuneContent, created_at FROM fortune_records WHERE openid = ? ORDER BY created_at DESC LIMIT 100", (openid,))
            records = c.fetchall()
            conn.close()
            return web.json_response({
                "success": True, 
                "list": [{"id":r[0],"name":r[1],"emoji":r[2],"content":r[3],"created_at":r[4]} for r in records]
            })
        elif record_type == "yaogua":
            c.execute("SELECT id, matter, guaData, aiResult, created_at FROM yaogua_records WHERE openid = ? ORDER BY created_at DESC LIMIT 100", (openid,))
            records = c.fetchall()
            conn.close()
            return web.json_response({
                "success": True, 
                "list": [{"id":r[0],"name":r[1],"content":r[2],"result":r[3],"created_at":r[4]} for r in records]
            })
        else:
            conn.close()
            return web.json_response({"success": False, "error": "未知类型"}, status=400)
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=500)

async def handle_yaogua_save(request):
    try:
        data = await request.json()
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("INSERT INTO yaogua_records (openid, matter, guaData, aiResult) VALUES (?, ?, ?, ?)", 
                  (data.get("openid",""), data.get("matter",""), json.dumps(data.get("guaData",{})), data.get("aiResult","")))
        conn.commit()
        conn.close()
        return web.json_response({"success": True})
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=500)

async def handle_feedback(request):
    try:
        data = await request.json()
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("INSERT INTO feedback (openid, content) VALUES (?, ?)", 
                  (data.get("openid",""), data.get("content","")))
        conn.commit()
        conn.close()
        return web.json_response({"success": True, "message": "反馈已提交，感谢您的建议！"})
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=500)

# ==================== 今日干支API ====================

async def handle_today(request):
    """今日干支和宜忌API"""
    try:
        from lunar_python import Lunar, Solar
        from datetime import datetime
        
        now = datetime.now()
        year = int(request.query.get("year", now.year))
        month = int(request.query.get("month", now.month))
        day = int(request.query.get("day", now.day))
        hour = int(request.query.get("hour", now.hour))
        
        solar = Solar.fromYmdHms(year, month, day, hour, 0, 0)
        lunar_obj = solar.getLunar()
        ba = lunar_obj.getEightChar()
        
        yearGz = ba.getYearGan() + ba.getYearZhi()
        monthGz = ba.getMonthGan() + ba.getMonthZhi()
        dayGz = ba.getDayGan() + ba.getDayZhi()
        hourGz = ba.getTimeGan() + ba.getTimeZhi()
        
        weekday_list = ["星期日", "星期一", "星期二", "星期三", "星期四", "星期五", "星期六"]
        weekday = weekday_list[now.weekday()]
        
        base_date = datetime(2020, 1, 1)
        target_date = datetime(year, month, day)
        days_diff = (target_date - base_date).days
        
        jianchu_list = ["建", "除", "满", "平", "定", "执", "破", "危", "成", "收", "开", "闭"]
        jianchu = jianchu_list[days_diff % 12]
        
        yi_list = [
            "祭祀、祈福、嫁娶、移徙、入宅", "动土、造屋、起基、定磉", "开市、交易、立券、挂匾",
            "栽种、纳畜、牧养", "开光、塑绘、出行、移徙", "会亲友、习艺、就医",
            "求医、疗病、针灸、服药", "扫舍、整手足甲、修饰垣墙", "平治道涂、修造畜舍",
            "经络、酝酿、开市、交易", "立券、交易、纳财、开仓", "出货财、开库藏、整地",
            "祈福、求嗣、上梁、竖柱", "置产、装修、动土、破土", "造庙、嫁娶、移徙、开市",
            "开光、塑绘、治病、针灸", "开市、交易、立券、挂匾", "祭祀、塑绘、开光",
            "祈福、还愿、晨钟、暮鼓", "扫舍、清洁、沐浴", "开光、开市、交易、立券",
            "动土、破土、安葬、启攒", "求嗣、嫁娶、移徙、入宅", "造屋、起基、定磉",
            "开市、交易、立券、挂匾", "栽种、牧养、开光、开市", "祈福、嫁娶、移徙",
            "祭祀、祈福、嫁娶、沐浴", "动土、造屋、起基、定磉", "开光、塑绘、出行"
        ]
        ji_list = [
            "开市、交易、立券、挂匾", "动土、破土、安葬、启攒", "嫁娶、移徙、开市",
            "栽种、牧养、开光、开市", "祈福、还愿、晨钟、暮鼓", "扫舍、清洁、沐浴",
            "开光、开市、交易、立券", "祭祀、塑绘、开光", "祈福、求嗣、上梁、竖柱",
            "置产、装修、动土、破土", "造庙、嫁娶、移徙、开市", "开光、塑绘、治病、针灸",
            "动土、破土、安葬、启攒", "求嗣、嫁娶、移徙、入宅", "造屋、起基、定磉",
            "开市、交易、立券、挂匾", "栽种、牧养、开光、开市", "祈福、嫁娶、移徙",
            "动土、造屋、起基、定磉", "开光、开市、交易、立券", "祭祀、祈福、嫁娶",
            "扫舍、整手足甲、修饰垣墙", "平治道涂、整地、破土", "经络、酝酿、开市、交易",
            "出货财、开库藏、整地", "祈福、求嗣、上梁、竖柱", "置产、装修、动土、破土",
            "造庙、嫁娶、移徙、开市", "开光、塑绘、治病、针灸"
        ]
        
        yi_full = yi_list[abs(days_diff) % 30]
        ji_full = ji_list[abs(days_diff) % 30]
        
        result = {
            "date": f"{year}年{month}月{day}日 {hour:02d}:{now.minute:02d} {weekday}",
            "nian": yearGz,
            "yue": monthGz,
            "ri": dayGz,
            "shi": hourGz,
            "jianchu": jianchu,
            "yiFull": yi_full,
            "jiFull": ji_full
        }
        
        return web.json_response({"success": True, "data": result})
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=500)

# ==================== 管理端相关 ====================

async def handle_admin_stats(request):
    try:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("SELECT COUNT(*), COUNT(DISTINCT openid) FROM users")
        user_stats = c.fetchone()
        c.execute("SELECT COUNT(*) FROM feedback")
        feedback_count = c.fetchone()[0]
        c.execute("SELECT COUNT(*) FROM fortune_records")
        fortune_count = c.fetchone()[0]
        c.execute("SELECT COUNT(*) FROM yaogua_records")
        yaogua_count = c.fetchone()[0]
        conn.close()
        return web.json_response({
            "success": True, 
            "data": {
                "total_users": user_stats[0] or 0,
                "active_users": user_stats[1] or 0,
                "feedback_count": feedback_count or 0,
                "fortune_count": fortune_count or 0,
                "yaogua_count": yaogua_count or 0
            }
        })
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=500)

async def handle_admin_users(request):
    try:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("SELECT openid, nickName, avatarUrl, gender, created_at FROM users ORDER BY created_at DESC LIMIT 100")
        users = c.fetchall()
        conn.close()
        return web.json_response({
            "success": True, 
            "list": [{"openid":u[0],"nickName":u[1],"avatarUrl":u[2],"gender":u[3],"created_at":u[4]} for u in users]
        })
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=500)

async def handle_admin_fortune(request):
    try:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("SELECT fortuneName, fortuneEmoji, COUNT(*) as cnt FROM fortune_records GROUP BY fortuneName ORDER BY cnt DESC")
        records = c.fetchall()
        conn.close()
        return web.json_response({
            "success": True, 
            "list": [{"name":r[0],"emoji":r[1],"count":r[2]} for r in records]
        })
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=500)

async def handle_admin_yaogua(request):
    try:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("SELECT openid, matter, guaData, aiResult, created_at FROM yaogua_records ORDER BY created_at DESC LIMIT 100")
        records = c.fetchall()
        conn.close()
        return web.json_response({
            "success": True, 
            "list": [{"openid":r[0],"matter":r[1],"guaData":r[2],"aiResult":r[3],"created_at":r[4]} for r in records]
        })
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=500)

async def handle_admin_feedback(request):
    try:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("SELECT openid, content, created_at FROM feedback ORDER BY created_at DESC LIMIT 100")
        records = c.fetchall()
        conn.close()
        return web.json_response({
            "success": True, 
            "list": [{"openid":r[0],"content":r[1],"created_at":r[2]} for r in records]
        })
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=500)

# ==================== 页面路由 ====================

async def handle_admin_page(request):
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <title>管理后台</title>
        <style>
            body { font-family: Arial; padding: 20px; }
            .stat-card { display: inline-block; padding: 20px; margin: 10px; background: #f5f5f5; border-radius: 8px; }
            table { border-collapse: collapse; width: 100%; margin-top: 20px; }
            th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
            th { background: #f5f5f5; }
        </style>
    </head>
    <body>
        <h1>六爻算命管理后台</h1>
        <div id="stats"></div>
        <h2>用户列表</h2>
        <div id="users"></div>
    </body>
    </html>
    """
    return web.Response(text=html, content_type='text/html')

# ==================== 导入API模块 ====================

# 六爻API
from apis.liuyao import handle_liuyao, handle_liuyao_ai

# 八字API
from apis.bazi import handle_bazi_full, handle_bazi_shensha, handle_bazi_kb
from prompts import BAZI_PROMPT as BAZI_AI_PROMPT

def format_bazi_response(text):
    import re
    text = re.sub(r'^###+\s*', '', text, flags=re.MULTILINE)
    text = re.sub(r'\*\*+(.*?)\*\*+', r'\1', text)
    text = re.sub(r'\*+(.*?)\*+', r'\1', text)
    text = re.sub(r'^-+\s*', '', text, flags=re.MULTILINE)
    text = re.sub(r'^\d+\.\s*', '', text, flags=re.MULTILINE)
    return text.strip()

async def handle_bazi_ai(request):
    try:
        data = await request.json()
        name = data.get("name", "")
        gender = data.get("gender", "")
        yearGanzhi = data.get("yearGanzhi", "")
        monthGanzhi = data.get("monthGanzhi", "")
        dayGanzhi = data.get("dayGanzhi", "")
        hourGanzhi = data.get("hourGanzhi", "")
        dayMaster = data.get("dayMaster", "")
        shishen = data.get("shishen", {})
        changsheng = data.get("changsheng", {})
        target_info = ""
        if data.get("targetDayun"):
            target_info = f"【大运】{data.get('targetDayun')}"
        elif data.get("targetLiuNian"):
            target_info = f"【流年】{data.get('targetLiuNian')}年"
        
        shishen_info = f"年干十神：{shishen.get('yearGanShishen','')}，月干十神：{shishen.get('monthGanShishen','')}，时干十神：{shishen.get('hourGanShishen','')}"
        changsheng_info = f"年柱长生：{changsheng.get('yearGanChangsheng','')}，月柱长生：{changsheng.get('monthGanChangsheng','')}，日柱长生：{changsheng.get('dayGanChangsheng','')}，时柱长生：{changsheng.get('hourGanChangsheng','')}"
        
        prompt = BAZI_AI_PROMPT.format(
            name=name,
            gender=gender,
            yearGanzhi=yearGanzhi,
            monthGanzhi=monthGanzhi,
            dayGanzhi=dayGanzhi,
            hourGanzhi=hourGanzhi,
            dayMaster=dayMaster,
            shishen_info=shishen_info,
            changsheng_info=changsheng_info,
            target_info=target_info
        )
        
        try:
            from api_config import MAAS_BASE_URL, API_KEY, MODEL_NAME
            url = f"{MAAS_BASE_URL}/v2/chat/completions"
            headers = {
                'Content-Type': 'application/json',
                'Authorization': f'Bearer {API_KEY}'
            }
            payload = {
                'model': MODEL_NAME,
                'messages': [{'role': 'user', 'content': prompt}],
                'stream': False,
                'max_tokens': 2000
            }
            import requests as req
            resp = req.post(url, json=payload, headers=headers, timeout=60)
            result = resp.json()
            if "choices" in result:
                content = result["choices"][0]["message"]["content"]
                clean = format_bazi_response(content)
                return web.json_response({"success": True, "data": clean})
            return web.json_response({"success": False, "error": str(result)}, status=400)
        except Exception as api_err:
            return web.json_response({"success": False, "error": f"AI服务调用失败: {str(api_err)}"}, status=500)
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=400)

# 万年历API
from apis.calendar import handle_calendar, handle_calendar_simple, handle_liu_yue, handle_liu_ri, handle_liu_shi

# 塔罗牌API
from apis.tarot import handle_tarot

# 星座API
try:
    from apis.astrology import handle_astrology
    HAS_ASTROLOGY = True
except ImportError:
    handle_astrology = None
    HAS_ASTROLOGY = False

# 梅花易数API
from apis.meihua import handle_meihua, handle_meihua_ai

# 通用API
from apis.common import (
    handle_true_solar, handle_china_location,
    handle_warm, handle_poison, handle_rainbow, handle_drink,
    handle_morning, handle_night, handle_answer
)

# API配置
from api_config import (
    handle_config_providers, handle_config_list, handle_config_active,
    handle_config_add, handle_config_switch, handle_config_delete, handle_config_update
)

# ==================== WebSocket ====================

async def handle_ai_gua(request):
    ws = web.WebSocketResponse()
    await ws.prepare(request)
    
    async for msg in ws:
        if msg.type == web.WSMsgType.TEXT:
            try:
                data = json.loads(msg.data)
                # AI处理逻辑
                await ws.send_json({"type": "result", "data": "处理中..."})
            except:
                pass
    return ws

# ==================== 初始化 ====================

async def init_app():
    app = web.Application()
    
    # 用户相关
    app.router.add_post("/api/user/login", handle_user_login)
    app.router.add_post("/api/user/update", handle_user_update)
    app.router.add_get("/api/user/info", handle_user_info)
    
    # 功能记录
    app.router.add_post("/api/fortune/save", handle_fortune_save)
    app.router.add_get("/api/fortune/rank", handle_fortune_rank)
    app.router.add_get("/api/fortune/history", handle_fortune_history)
    app.router.add_post("/api/yaogua/save", handle_yaogua_save)
    app.router.add_post("/api/feedback", handle_feedback)
    
    # 八字API
    app.router.add_get("/api/bazi/full", handle_bazi_full)
    app.router.add_post("/api/bazi/full", handle_bazi_full)
    app.router.add_get("/api/bazi/shensha", handle_bazi_shensha)
    app.router.add_get("/api/bazi/kb", handle_bazi_kb)
    app.router.add_post("/api/bazi/ai", handle_bazi_ai)
    
    # 六爻API
    app.router.add_get("/api/liuyao", handle_liuyao)
    app.router.add_get("/api/liuyao/ai", handle_liuyao_ai)
    
    # 万年历API
    app.router.add_get("/api/calendar", handle_calendar)
    app.router.add_get("/api/calendar/liu-yue", handle_liu_yue)
    app.router.add_get("/api/calendar/liu-ri", handle_liu_ri)
    app.router.add_get("/api/calendar/liu-shi", handle_liu_shi)
    
    # 梅花易数API
    app.router.add_get("/api/meihua", handle_meihua)
    app.router.add_get("/api/meihua/ai", handle_meihua_ai)
    
    # 塔罗牌API
    app.router.add_get("/api/tarot", handle_tarot)
    
    # 星座API
    if HAS_ASTROLOGY:
        app.router.add_get("/api/astrology", handle_astrology)
    
    # 通用工具
    app.router.add_get("/api/tool/true-solar", handle_true_solar)
    app.router.add_get("/api/tool/china-location", handle_china_location)
    app.router.add_get("/api/tool/warm", handle_warm)
    app.router.add_get("/api/tool/poison", handle_poison)
    app.router.add_get("/api/tool/rainbow", handle_rainbow)
    app.router.add_get("/api/tool/drunk", handle_drink)
    app.router.add_get("/api/tool/morning", handle_morning)
    app.router.add_get("/api/tool/night", handle_night)
    app.router.add_get("/api/tool/answer", handle_answer)
    
    # 今日干支
    app.router.add_get("/api/today", handle_today)
    
    # 管理端
    app.router.add_get("/admin", handle_admin_page)
    app.router.add_get("/admin.html", handle_admin_page)
    app.router.add_get("/api/admin/stats", handle_admin_stats)
    app.router.add_get("/api/admin/users", handle_admin_users)
    app.router.add_get("/api/admin/fortune", handle_admin_fortune)
    app.router.add_get("/api/admin/yaogua", handle_admin_yaogua)
    app.router.add_get("/api/admin/feedback", handle_admin_feedback)
    
    # 配置API
    app.router.add_get("/api/config/providers", handle_config_providers)
    app.router.add_get("/api/config/list", handle_config_list)
    app.router.add_get("/api/config/active", handle_config_active)
    app.router.add_post("/api/config/add", handle_config_add)
    app.router.add_post("/api/config/switch", handle_config_switch)
    app.router.add_post("/api/config/delete", handle_config_delete)
    app.router.add_post("/api/config/update", handle_config_update)
    
    # WebSocket
    app.router.add_get("/ws", handle_ai_gua)
    app.router.add_get("/api/ws", handle_ai_gua)
    
    return app

def main():
    init_db()
    app = asyncio.run(init_app())
    web.run_app(app, host='0.0.0.0', port=8084)

if __name__ == '__main__':
    main()
