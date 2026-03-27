#!/usr/bin/env python3
"""
六爻AI后端服务 - 支持后台管理
"""

import os
import sys

# 添加项目根目录到 Python 路径（必须在其他import之前）
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)
lib_path = os.path.join(project_root, 'Lib')
site_packages = os.path.join(lib_path, 'site-packages')
if lib_path not in sys.path:
    sys.path.insert(0, lib_path)
if site_packages not in sys.path:
    sys.path.insert(0, site_packages)

import asyncio
import json
import configparser
from datetime import datetime

# 配置文件路径
CONFIG_FILE = os.path.join(os.path.dirname(__file__), 'config.ini')

# 讯飞星辰Maas配置
MAAS_BASE_URL = "https://maas-coding-api.cn-huabei-1.xf-yun.com"
MODEL_NAME = "astron-code-latest"
MAAS_API_KEY = "d77d672c155305196836da5d8cf13aa6:ODgwZTJmNGViNjZjZjM1YjY0MmQ2ZTFi"

# 默认配置（兼容旧配置）
DEFAULT_CONFIG = {
    'API_KEY': MAAS_API_KEY,
    'MODEL': MODEL_NAME,
    'API_URL': MAAS_BASE_URL,
    'SYSTEM_PROMPT': '你是一位专业的命理大师，精通六爻、梅花易数、八字等易学预测。',
}

def load_config():
    config = configparser.ConfigParser()
    if os.path.exists(CONFIG_FILE):
        config.read(CONFIG_FILE)
    
    result = {}
    for key in DEFAULT_CONFIG:
        try:
            section = 'API' if 'API' in key or 'URL' in key else 'System'
            result[key.lower()] = config.get(section, key)
        except:
            result[key.lower()] = DEFAULT_CONFIG[key]
    return result

def save_config(data):
    config = configparser.ConfigParser()
    if os.path.exists(CONFIG_FILE):
        config.read(CONFIG_FILE)
    
    if not config.has_section('API'):
        config.add_section('API')
    if not config.has_section('System'):
        config.add_section('System')
    
    if 'api_key' in data:
        config.set('API', 'API_KEY', data['api_key'])
    if 'model' in data:
        config.set('API', 'MODEL', data['model'])
    if 'api_url' in data:
        config.set('API', 'API_URL', data['api_url'])
    if 'system_prompt' in data:
        config.set('System', 'SYSTEM_PROMPT', data['system_prompt'])
    
    with open(CONFIG_FILE, 'w') as f:
        config.write(f)
    return True

CONFIG = load_config()
API_KEY = CONFIG.get('api_key', DEFAULT_CONFIG['API_KEY'])
MODEL = CONFIG.get('model', DEFAULT_CONFIG['MODEL'])
SILICON_FLOW_API_URL = CONFIG.get('api_url', DEFAULT_CONFIG['API_URL'])
SYSTEM_PROMPT = CONFIG.get('system_prompt', DEFAULT_CONFIG['SYSTEM_PROMPT'])

import websockets
import aiohttp
from aiohttp import web

clients = set()

# ==================== AI指令模板 ====================
from prompts import LIUYAO_PROMPT, MEIHUA_PROMPT, BAZI_PROMPT

# 指令模板映射
PROMPT_TEMPLATES = {
    '六爻': LIUYAO_PROMPT,
    '梅花易数': MEIHUA_PROMPT,
    '八字': BAZI_PROMPT
}

def generate_prompt(matter, gua_data):
    gua_type = gua_data.get('guaType', '六爻')
    template = PROMPT_TEMPLATES.get(gua_type, LIUYAO_PROMPT)
    
    return template.format(
        matter=matter or '未指定具体事项',
        guaInfo=gua_data.get('guaInfo', ''),
        dongYao=gua_data.get('dongYao', '无'),
        guaXing=gua_data.get('guaXing', '普通卦象'),
        riGan=gua_data.get('riGan', ''),
        riGz=gua_data.get('riGz', ''),
        ti=gua_data.get('ti', ''),
        yong=gua_data.get('yong', '')
    )

def format_response(text):
    """格式化AI响应文本，去除Markdown符号"""
    import re
    # 去除 ### 标题标记
    text = re.sub(r'^#{1,6}\s*', '', text, flags=re.MULTILINE)
    # 去除 **粗体** 标记
    text = re.sub(r'\*\*(.*?)\*\*', r'\1', text)
    # 去除 *斜体* 标记
    text = re.sub(r'\*(.*?)\*', r'\1', text)
    # 去除 __粗体__ 标记
    text = re.sub(r'__(.*?)__', r'\1', text)
    # 去除 _斜体_ 标记
    text = re.sub(r'_(.*?)_', r'\1', text)
    # 去除 `行内代码` 标记
    text = re.sub(r'`(.*?)`', r'\1', text)
    # 去除列表标记 - 和 *
    text = re.sub(r'^[\-\*]\s+', '', text, flags=re.MULTILINE)
    # 去除有序列表标记
    text = re.sub(r'^\d+\.\s+', '', text, flags=re.MULTILINE)
    # 去除 > 引用标记
    text = re.sub(r'^>\s*', '', text, flags=re.MULTILINE)
    # 去除多余空行
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text.strip()

async def call_maas_stream(prompt):
    """使用讯飞星辰Maas API"""
    headers = {"Authorization": f"Bearer {MAAS_API_KEY}", "Content-Type": "application/json"}
    payload = {
        "model": MODEL_NAME,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7,
        "max_tokens": 2048,
        "stream": True
    }

    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(f"{MAAS_BASE_URL}/v2/chat/completions", json=payload, headers=headers) as resp:
                async for line in resp.content:
                    line = line.decode('utf-8').strip()
                    if line.startswith('data: '):
                        data = line[6:]
                        if data == '[DONE]':
                            break
                        try:
                            chunk = json.loads(data)
                            content = chunk.get('choices', [{}])[0].get('delta', {}).get('content', '')
                            if content:
                                yield content
                        except:
                            continue
    except Exception as e:
        yield f"[错误]: {str(e)}"

# 兼容旧函数名
call_silicon_flow_stream = call_maas_stream

async def websocket_handler(request):
    ws = web.WebSocketResponse()
    await ws.prepare(request)
    
    clients.add(request)
    
    try:
        async for msg in ws:
            if msg.type == aiohttp.WSMsgType.TEXT:
                try:
                    data = json.loads(msg.data)
                    msg_type = data.get('type')

                    if msg_type == 'ai_gua':
                        matter = data.get('matter', '')
                        gua_data = data.get('guaData', {})
                        prompt = generate_prompt(matter, gua_data)

                        full_content = ""
                        async for content_chunk in call_silicon_flow_stream(prompt):
                            # 对每个chunk去除Markdown符号
                            chunk = format_response(content_chunk)
                            full_content += chunk
                            await ws.send_json({'type': 'content', 'content': chunk})

                        await ws.send_json({'type': 'done', 'content': full_content})

                    elif msg_type == 'health':
                        await ws.send_json({'type': 'health', 'status': 'ok'})

                    else:
                        await ws.send_json({'type': 'error', 'message': f'未知类型: {msg_type}'})

                except json.JSONDecodeError:
                    await ws.send_json({'type': 'error', 'message': 'JSON解析错误'})
                except Exception as e:
                    await ws.send_json({'type': 'error', 'message': str(e)})
    finally:
        clients.discard(request)
    
    return ws

async def health_handler(request):
    return web.json_response({'status': 'ok', 'time': datetime.now().isoformat()})

async def admin_config_get(request):
    config = load_config()
    if config.get('api_key') and len(config['api_key']) > 10:
        config['api_key'] = config['api_key'][:8] + '****' + config['api_key'][-4:]
    return web.json_response(config)

async def admin_config_post(request):
    try:
        data = await request.json()
        save_config(data)
        
        global API_KEY, MODEL, SILICON_FLOW_API_URL, SYSTEM_PROMPT
        c = load_config()
        API_KEY = c.get('api_key', DEFAULT_CONFIG['API_KEY'])
        MODEL = c.get('model', DEFAULT_CONFIG['MODEL'])
        SILICON_FLOW_API_URL = c.get('api_url', DEFAULT_CONFIG['API_URL'])
        SYSTEM_PROMPT = c.get('system_prompt', DEFAULT_CONFIG['SYSTEM_PROMPT'])
        
        return web.json_response({'success': True})
    except Exception as e:
        return web.json_response({'success': False, 'error': str(e)}, status=500)

async def admin_page(request):
    with open(os.path.join(os.path.dirname(__file__), 'admin.html'), 'r') as f:
        return web.Response(text=f.read(), content_type='text/html')

async def main():
    app = web.Application()
    app.router.add_get('/health', health_handler)
    app.router.add_get('/api/admin/config', admin_config_get)
    app.router.add_post('/api/admin/config', admin_config_post)
    app.router.add_get('/admin', admin_page)
    app.router.add_get('/', admin_page)
    app.router.add_get('/ws', websocket_handler)
    
    runner = web.AppRunner(app)
    await runner.setup()
    
    site = web.TCPSite(runner, '0.0.0.0', 8084)
    await site.start()
    
    await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())
