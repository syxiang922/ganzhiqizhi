#!/usr/bin/env python3
"""六爻AI解读API - 使用讯飞星辰Maas平台"""
import re
import requests
from aiohttp import web
from prompts import LIUYAO_PROMPT

MAAS_BASE_URL = "https://maas-coding-api.cn-huabei-1.xf-yun.com"
MODEL_NAME = "astron-code-latest"
API_KEY = "d77d672c155305196836da5d8cf13aa6:ODgwZTJmNGViNjZjZjM1YjY0MmQ2ZTFi"

def format_response(text):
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

async def handle_liuyao_ai(request):
    try:
        reason = request.query.get("reason", "占事")
        ben_gua = request.query.get("ben_gua", "巽卦")
        bian_gua = request.query.get("bian_gua", "")
        moving = request.query.get("moving", "无")
        gua_info = request.query.get("gua_info", "")
        gua_xing = request.query.get("gua_xing", "")
        ri_gan = request.query.get("ri_gan", "")
        ri_gz = request.query.get("ri_gz", "")
        year = request.query.get("year", "")
        month = request.query.get("month", "")
        day = request.query.get("day", "")
        hour = request.query.get("hour", "")
        
        prompt = LIUYAO_PROMPT.format(
            matter=reason,
            guaInfo=gua_info,
            dongYao=moving,
            guaXing=gua_xing,
            riGan=ri_gan,
            riGz=ri_gz
        )
        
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
            clean_content = format_response(content)
            return web.json_response({"success": True, "data": {"interpretation": clean_content}})
        return web.json_response({"success": False, "error": str(result)}, status=400)
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=400)
