# -*- coding: utf-8 -*-
"""梅花易数AI解读接口"""
from aiohttp import web
from prompts import MEIHUA_PROMPT
import requests

MAAS_BASE_URL = "https://maas-coding-api.cn-huabei-1.xf-yun.com"
MODEL_NAME = "astron-code-latest"
API_KEY = "d77d672c155305196836da5d8cf13aa6:ODgwZTJmNGViNjZjZjM1YjY0MmQ2ZTFi"


def format_response(text):
    import re
    text = re.sub(r'^#{1,6}\s*', '', text, flags=re.MULTILINE)
    text = re.sub(r'\*\*(.*?)\*\*', r'\1', text)
    text = re.sub(r'\*(.*?)\*', r'\1', text)
    text = re.sub(r'__(.*?)__', r'\1', text)
    text = re.sub(r'_(.*?)_', r'\1', text)
    text = re.sub(r'`(.*?)`', r'\1', text)
    text = re.sub(r'^[\-\*]\s+', '', text, flags=re.MULTILINE)
    text = re.sub(r'^\d+\.\s*', '', text, flags=re.MULTILINE)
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
            clean_content = format_response(content)
            return web.json_response({"success": True, "data": {"interpretation": clean_content}})
        return web.json_response({"success": False, "error": str(result)}, status=400)
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=400)
