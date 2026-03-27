#!/usr/bin/env python3
"""
API配置管理模块
支持多API服务商切换
"""

import json
import sqlite3
from aiohttp import web

# API服务商配置
API_PROVIDERS = {
    "siliconflow": {
        "name": "硅基流动 (SiliconFlow)",
        "baseUrl": "https://api.siliconflow.cn/v1/chat/completions",
        "defaultModel": "Pro/zai-org/GLM-4.7",
        "supportsStream": True
    },
    "openai": {
        "name": "OpenAI",
        "baseUrl": "https://api.openai.com/v1/chat/completions",
        "defaultModel": "gpt-3.5-turbo",
        "supportsStream": True
    },
    "anthropic": {
        "name": "Anthropic Claude",
        "baseUrl": "https://api.anthropic.com/v1/messages",
        "defaultModel": "claude-3-haiku-20240307",
        "supportsStream": True
    },
    "moonshot": {
        "name": "月之暗面 (Moonshot)",
        "baseUrl": "https://api.moonshot.cn/v1/chat/completions",
        "defaultModel": "moonshot-v1-8k",
        "supportsStream": True
    },
    "deepseek": {
        "name": "DeepSeek",
        "baseUrl": "https://api.deepseek.com/v1/chat/completions",
        "defaultModel": "deepseek-chat",
        "supportsStream": True
    },
    "zhipu": {
        "name": "智谱AI (Zhipu)",
        "baseUrl": "https://open.bigmodel.cn/api/paas/v4/chat/completions",
        "defaultModel": "glm-4",
        "supportsStream": True
    },
    "azure": {
        "name": "Azure OpenAI",
        "baseUrl": "",
        "defaultModel": "gpt-35-turbo",
        "supportsStream": True
    },
    "iflytek": {
        "name": "科大讯飞 (iFlytek)",
        "baseUrl": "https://spark-api.xf-yun.com/v3.5/chat",
        "defaultModel": "spark-3.0",
        "supportsStream": True,
        "models": {
            "spark-lite": "星火Lite (免费版)",
            "spark-1.5": "星火V1.5",
            "spark-2.0": "星火V2.0",
            "spark-3.0": "星火V3.0",
            "spark-3.5": "星火V3.5"
        }
    }
}

# 内存存储的API配置
_api_configs = [
    {
        "id": 1,
        "name": "默认配置",
        "provider": "siliconflow",
        "apiKey": "sk-eyroeezchtvdklqhyuvaifyrrhsvemkucenexuvgvvmdcnlm",
        "model": "Pro/zai-org/GLM-4.7",
        "isActive": True,
        "createdAt": "2026-03-13T01:29:25.630Z"
    },
    {
        "id": 2,
        "name": "讯飞星火",
        "provider": "iflytek",
        "apiKey": "",
        "model": "spark-3.0",
        "isActive": False,
        "createdAt": "2026-03-13T01:29:25.630Z"
    }
]
_active_config_id = 1

def get_db_path():
    import os
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), 'api_config.db')

def init_api_db():
    """初始化API配置表"""
    conn = sqlite3.connect(get_db_path())
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS api_configs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        provider TEXT NOT NULL,
        api_key TEXT,
        model TEXT,
        is_active INTEGER DEFAULT 0,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    
    # 如果表为空，插入默认配置
    c.execute("SELECT COUNT(*) FROM api_configs")
    if c.fetchone()[0] == 0:
        c.execute("INSERT INTO api_configs (name, provider, api_key, model, is_active) VALUES (?, ?, ?, ?, ?)",
            ("默认配置", "siliconflow", "sk-eyroeezchtvdklqhyuvaifyrrhsvemkucenexuvgvvmdcnlm", "Pro/zai-org/GLM-4.7", 1))
    
    conn.commit()
    conn.close()

def load_api_configs():
    """从数据库加载API配置"""
    global _api_configs, _active_config_id
    conn = sqlite3.connect(get_db_path())
    c = conn.cursor()
    c.execute("SELECT id, name, provider, api_key, model, is_active, created_at FROM api_configs")
    rows = c.fetchall()
    conn.close()
    
    _api_configs = []
    for r in rows:
        _api_configs.append({
            "id": r[0],
            "name": r[1],
            "provider": r[2],
            "apiKey": r[3] or "",
            "model": r[4] or "",
            "isActive": r[5] == 1,
            "createdAt": r[6]
        })
        if r[5] == 1:
            _active_config_id = r[0]

def get_active_config():
    """获取当前活动的API配置"""
    for config in _api_configs:
        if config["id"] == _active_config_id:
            provider = API_PROVIDERS.get(config["provider"], {})
            return {
                **config,
                "providerName": provider.get("name", config["provider"]),
                "baseUrl": provider.get("baseUrl", "")
            }
    return _api_configs[0] if _api_configs else None

# API handlers
async def handle_config_providers(request):
    """获取支持的API服务商列表"""
    providers = []
    for key, value in API_PROVIDERS.items():
        providers.append({
            "id": key,
            "name": value["name"],
            "defaultModel": value["defaultModel"],
            "supportsStream": value["supportsStream"],
            "models": value.get("models", {})
        })
    return web.json_response({"success": True, "providers": providers})

async def handle_config_list(request):
    """获取所有API配置"""
    load_api_configs()
    configs = []
    for c in _api_configs:
        configs.append({
            **c,
            "apiKey": ("••••••••" + c["apiKey"][-4:]) if c["apiKey"] else "",
            "isActive": c["id"] == _active_config_id
        })
    return web.json_response({
        "success": True,
        "configs": configs,
        "activeConfigId": _active_config_id
    })

async def handle_config_active(request):
    """获取当前活动的API配置"""
    load_api_configs()
    config = get_active_config()
    if config:
        safe_config = {
            **config,
            "apiKey": ("••••••••" + config["apiKey"][-4:]) if config["apiKey"] else "",
            "providerName": API_PROVIDERS.get(config["provider"], {}).get("name", config["provider"])
        }
        return web.json_response({"success": True, "config": safe_config})
    return web.json_response({"success": False, "error": "No config"})

async def handle_config_add(request):
    """添加新的API配置"""
    try:
        data = await request.json()
        name = data.get("name")
        provider = data.get("provider")
        apiKey = data.get("apiKey")
        model = data.get("model") or API_PROVIDERS.get(provider, {}).get("defaultModel", "")
        
        if not name or not provider or not apiKey:
            return web.json_response({"success": False, "error": "缺少必要参数：name, provider, apiKey"}, status=400)
        
        conn = sqlite3.connect(get_db_path())
        c = conn.cursor()
        c.execute("INSERT INTO api_configs (name, provider, api_key, model, is_active) VALUES (?, ?, ?, ?, 0)",
            (name, provider, apiKey, model))
        new_id = c.lastrowid
        conn.commit()
        conn.close()
        
        load_api_configs()
        
        return web.json_response({
            "success": True,
            "config": {
                "id": new_id,
                "name": name,
                "provider": provider,
                "apiKey": "••••••••" + apiKey[-4:],
                "model": model
            }
        })
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=500)

async def handle_config_switch(request):
    """切换活动的API配置"""
    try:
        data = await request.json()
        config_id = data.get("configId")
        
        conn = sqlite3.connect(get_db_path())
        c = conn.cursor()
        c.execute("UPDATE api_configs SET is_active = 0")
        c.execute("UPDATE api_configs SET is_active = 1 WHERE id = ?", (config_id,))
        conn.commit()
        conn.close()
        
        load_api_configs()
        config = get_active_config()
        
        return web.json_response({
            "success": True,
            "message": f"已切换到: {config['name']}",
            "activeConfigId": config_id
        })
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=500)

async def handle_config_delete(request):
    """删除API配置"""
    try:
        data = await request.json()
        config_id = data.get("configId")
        
        conn = sqlite3.connect(get_db_path())
        c = conn.cursor()
        c.execute("SELECT COUNT(*) FROM api_configs")
        count = c.fetchone()[0]
        
        if count <= 1:
            conn.close()
            return web.json_response({"success": False, "error": "至少保留一个API配置"}, status=400)
        
        c.execute("DELETE FROM api_configs WHERE id = ?", (config_id,))
        
        # 如果删除的是当前活动配置，切换到第一个
        c.execute("SELECT is_active FROM api_configs WHERE id = ?", (config_id,))
        was_active = c.fetchone()
        
        if was_active and was_active[0] == 1:
            c.execute("UPDATE api_configs SET is_active = 1 WHERE id = (SELECT id FROM api_configs LIMIT 1)")
        
        conn.commit()
        conn.close()
        
        load_api_configs()
        
        return web.json_response({
            "success": True,
            "message": "配置已删除",
            "activeConfigId": _active_config_id
        })
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=500)

async def handle_config_update(request):
    """更新API配置"""
    try:
        data = await request.json()
        config_id = data.get("configId")
        name = data.get("name")
        apiKey = data.get("apiKey")
        model = data.get("model")
        
        conn = sqlite3.connect(get_db_path())
        c = conn.cursor()
        
        updates = []
        params = []
        if name:
            updates.append("name = ?")
            params.append(name)
        if apiKey:
            updates.append("api_key = ?")
            params.append(apiKey)
        if model:
            updates.append("model = ?")
            params.append(model)
        
        if updates:
            params.append(config_id)
            c.execute(f"UPDATE api_configs SET {', '.join(updates)} WHERE id = ?", params)
            conn.commit()
        
        conn.close()
        
        load_api_configs()
        config = next((c for c in _api_configs if c["id"] == config_id), None)
        
        return web.json_response({
            "success": True,
            "message": "配置已更新",
            "config": {
                **config,
                "apiKey": ("••••••••" + config["apiKey"][-4:]) if config["apiKey"] else ""
            } if config else None
        })
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=500)

# 初始化
init_api_db()
load_api_configs()
