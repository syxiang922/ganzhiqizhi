# -*- coding: utf-8 -*-
"""八字AI解读接口"""
from aiohttp import web
from prompts import BAZI_PROMPT
import requests

MAAS_BASE_URL = "https://maas-coding-api.cn-huabei-1.xf-yun.com"
MODEL_NAME = "astron-code-latest"
API_KEY = "d77d672c155305196836da5d8cf13aa6:ODgwZTJmNGViNjZjZjM1YjY0MmQ2ZTFi"


def format_response(text):
    import re
    text = re.sub(r'^###+\s*', '', text, flags=re.MULTILINE)
    text = re.sub(r'\*\*+(.*?)\*\*+', r'\1', text)
    text = re.sub(r'\*+(.*?)\*+', r'\1', text)
    text = re.sub(r'^-+', '', text, flags=re.MULTILINE)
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

        prompt = BAZI_PROMPT.format(
            name=name,
            gender=gender,
            yearGanzhi=yearGanzhi,
            monthGanzhi=monthGanzhi,
            dayGanzhi=dayGanzhi,
            hourGanzhi=hourGanzhi,
            dayMaster=dayMaster,
            shishen_info=shishen_info,
            changsheng_info=changsheng_info,
            target_info=target_info,
            matter='',
            guaInfo='',
            riGan='',
            riGz=''
        )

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

        resp = requests.post(url, json=payload, headers=headers, timeout=60)
        result = resp.json()
        if "choices" in result:
            content = result["choices"][0]["message"]["content"]
            clean = format_response(content)
            return web.json_response({"success": True, "data": clean})
        return web.json_response({"success": False, "error": str(result)}, status=400)
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=400)
