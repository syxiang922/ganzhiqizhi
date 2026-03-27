#!/usr/bin/env python3
"""
塔罗牌API
"""

import random
from aiohttp import web

# 塔罗牌大阿尔卡纳
TAROT_MAJOR = [
    {"name": "愚人", "name_en": "The Fool", "meaning": "新开始、自由、冒险"},
    {"name": "魔术师", "name_en": "The Magician", "meaning": "创造力、技能、意志力"},
    {"name": "女祭司", "name_en": "The High Priestess", "meaning": "直觉、智慧、潜意识"},
    {"name": "皇后", "name_en": "The Empress", "meaning": "丰盛、母性、创造力"},
    {"name": "皇帝", "name_en": "The Emperor", "meaning": "权威、稳定、控制"},
    {"name": "教皇", "name_en": "The Hierophant", "meaning": "传统、教导、信仰"},
    {"name": "恋人", "name_en": "The Lovers", "meaning": "爱情、和谐、选择"},
    {"name": "战车", "name_en": "The Chariot", "meaning": "胜利、意志、决心"},
    {"name": "力量", "name_en": "Strength", "meaning": "勇气、耐心、内在力量"},
    {"name": "隐士", "name_en": "The Hermit", "meaning": "内省、智慧、指引"},
    {"name": "命运之轮", "name_en": "Wheel of Fortune", "meaning": "命运、转变、机遇"},
    {"name": "正义", "name_en": "Justice", "meaning": "平衡、正义、因果"},
    {"name": "倒吊人", "name_en": "The Hanged Man", "meaning": "牺牲、等待、换位思考"},
    {"name": "死神", "name_en": "Death", "meaning": "结束、转变、重生"},
    {"name": "节制", "name_en": "Temperance", "meaning": "平衡、耐心、中庸"},
    {"name": "恶魔", "name_en": "The Devil", "meaning": "束缚、欲望、物质主义"},
    {"name": "塔", "name_en": "The Tower", "meaning": "突变、破旧立新、启示"},
    {"name": "星星", "name_en": "The Star", "meaning": "希望、灵感、平静"},
    {"name": "月亮", "name_en": "The Moon", "meaning": "幻觉、直觉、未知"},
    {"name": "太阳", "name_en": "The Sun", "meaning": "成功、活力、快乐"},
    {"name": "审判", "name_en": "Judgement", "meaning": "重生、觉醒、救赎"},
    {"name": "世界", "name_en": "The World", "meaning": "完成、成就、循环"}
]

# 塔罗牌小阿尔卡纳
TAROT_MINOR = {
    "wands": [
        {"name": "权杖Ace", "meaning": "新机会、灵感、创造力"},
        {"name": "权杖2", "meaning": "计划、决策、领导力"},
        {"name": "权杖3", "meaning": "成长、扩张、旅行"},
    ],
    "cups": [
        {"name": "圣杯Ace", "meaning": "新感情、爱、直觉"},
        {"name": "圣杯2", "meaning": "关系、 partnership、友谊"},
        {"name": "圣杯3", "meaning": "庆祝、团体、欢乐"},
    ],
    "swords": [
        {"name": "宝剑Ace", "meaning": "新想法、清晰、真理"},
        {"name": "宝剑2", "meaning": "困境、抉择、僵局"},
        {"name": "宝剑3", "meaning": "伤心、背叛、痛苦"},
    ],
    "pentacles": [
        {"name": "金币Ace", "meaning": "新事业、物质收获"},
        {"name": "金币2", "meaning": "平衡、资源、时间管理"},
        {"name": "金币3", "meaning": "学习、实践、技能"},
    ]
}

def draw_cards(num=3):
    """随机抽牌"""
    all_cards = TAROT_MAJOR.copy()
    
    # 添加小阿尔卡纳
    for suit, cards in TAROT_MINOR.items():
        all_cards.extend(cards)
    
    drawn = random.sample(all_cards, min(num, len(all_cards)))
    return drawn

async def handle_tarot(request):
    """塔罗牌API"""
    try:
        num = int(request.query.get("num", 3))
        question = request.query.get("question", "")
        
        cards = draw_cards(num)
        
        result = {
            "question": question,
            "cards": cards
        }
        
        return web.json_response({"success": True, "data": result})
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=400)
