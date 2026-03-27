#!/usr/bin/env python3
"""
趣味API - 暖心语录、毒鸡汤、彩虹屁等
"""

import random
from aiohttp import web

# 暖心语录
WARM_QUOTES = [
    "你已经很棒了！每一天的你都在进步 💪",
    "记得照顾好自己，你很重要 🌟",
    "努力的你最美/最帅了！✨",
    "别担心，一切都会好起来的 🌈",
    "你值得拥有最好的一切 ❤️",
    "今天也要加油哦！💪",
    "你的笑容是最好的礼物 😊",
    "相信自己的能力，你比想象中更强大 🌟",
    "每一天都是新的开始加油！🚀",
    "你真的很优秀，不要怀疑自己 💯",
    "累了就休息，你不需要每时每刻都坚强 🫂",
    "你的努力一定会有回报的 🌻",
    "记得喝水，记得吃饭，记得照顾好自己 🍎",
    "你配得上所有的美好 🎁",
    "今天也是元气满满的一天！⚡"
]

# 毒鸡汤
POISON_SOUP = [
    "努力不一定成功，但不努力一定很轻松。",
    "之所以毒鸡汤，是因为现实太苦了。",
    "你只看到别人的成功，却没看到别人的背景。",
    "只要功夫深，铁杵磨成针，但针也是用来织布的。",
    "生活不止眼前的苟且，还有明天的苟且。",
    "咸鱼翻身了还是咸鱼，只是翻了一下。",
    "失败是成功之母，但成功率不是100%。",
    "你全力以赴的样子真好看，像极了垂死挣扎。",
    "有时候你不努力一下，都不知道什么叫绝望。",
    "好好珍惜今天，因为明天会更惨。"
]

# 彩虹屁
RAINBOW_FARTS = [
    "你笑起来的亚子真好看，像春天的花一样 🌸",
    "你怎么这么聪明！太厉害了吧 🎉",
    "有你是我的福气，你是我的宝贝 💎",
    "你一定是上帝派来的天使吧 👼",
    "你的眼睛里有星星 🌟",
    "你认真工作的样子真帅/美！💼",
    "你太优秀了，我都要被你迷倒了 😍",
    "有你这种朋友我三生有幸 🙏",
    "你怎么什么都会！也太全能了吧 🌈",
    "你的存在就是美好本身 ✨"
]

# 每日一句毒舌
DRUNK_TONGUE = [
    "你善良得像个孩子单纯的让人想骗。",
    "虽然你傻，但你傻得可爱呀。",
    "你属什么的？属浪漫的吗？不然怎么这么甜。",
    "别熬夜了，对手机不好。",
    "你要是丑一点，我还能带你逛逛街吃吃饭看星星看月亮，你那么好看，我只想看你。",
    "你的眼神真不好使，竟然看不到我的魅力。",
    "虽然你不是什么大人物，但在爱你的人心里，你是全世界。"
]

# 早安语录
MORNING_QUOTES = [
    "早安！新的一天新的开始 🌅",
    "早上好！记得吃早餐哦 🍳",
    "早安！今天的你也很棒 💪",
    "又是元气满满的一天！冲鸭！⚡",
    "早安！希望今天一切顺利 🌈",
    "起床啦！美好的一天在等你 ✨",
    "早安！记得保持好心情 😊",
    "新的一天开始了，要加油哦！🚀"
]

# 晚安语录
NIGHT_QUOTES = [
    "晚安！好梦 🌙",
    "早点休息，明天见 💤",
    "晚安！好梦相伴 🌟",
    "睡个好觉，明天会更好 🌈",
    "晚安！记得梦想哦 💫",
    "好梦！你是最棒的 🛏️",
    "晚安！爱你的人会梦到你 ❤️"
]

# 随机问答
ANSWERS = [
    "是的，没错！", "必须的！", "那还用说！", 
    "肯定的呀！", "没错儿！", "必须的必！",
    "那必须啊！", "可不咋地！", "妥妥的！", "必须的呀！"
]

def get_answer():
    """随机回答"""
    return random.choice(ANSWERS)

async def handle_warm(request):
    """暖心语录API"""
    try:
        quote = random.choice(WARM_QUOTES)
        return web.json_response({"success": True, "data": {"type": "暖心语录", "content": quote}})
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=400)

async def handle_poison(request):
    """毒鸡汤API"""
    try:
        quote = random.choice(POISON_SOUP)
        return web.json_response({"success": True, "data": {"type": "毒鸡汤", "content": quote}})
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=400)

async def handle_rainbow(request):
    """彩虹屁API"""
    try:
        quote = random.choice(RAINBOW_FARTS)
        return web.json_response({"success": True, "data": {"type": "彩虹屁", "content": quote}})
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=400)

async def handle_drink(request):
    """毒舌API"""
    try:
        quote = random.choice(DRUNK_TONGUE)
        return web.json_response({"success": True, "data": {"type": "毒舌", "content": quote}})
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=400)

async def handle_morning(request):
    """早安API"""
    try:
        quote = random.choice(MORNING_QUOTES)
        return web.json_response({"success": True, "data": {"type": "早安", "content": quote}})
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=400)

async def handle_night(request):
    """晚安API"""
    try:
        quote = random.choice(NIGHT_QUOTES)
        return web.json_response({"success": True, "data": {"type": "晚安", "content": quote}})
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=400)

async def handle_answer(request):
    """随机回答API"""
    try:
        answer = get_answer()
        return web.json_response({"success": True, "data": {"answer": answer}})
    except Exception as e:
        return web.json_response({"success": False, "error": str(e)}, status=400)
