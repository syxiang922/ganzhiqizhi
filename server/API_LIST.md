# API接口清单

## 服务器地址
- 开发环境: `http://localhost:8080`
- 生产环境: `http://118.25.85.18:8080`

---

## 1. 用户相关 `/api/user`

| 接口 | 方法 | 说明 |
|------|------|------|
| `/api/user/login` | POST | 用户登录 |
| `/api/user/update` | POST | 更新用户信息 |
| `/api/user/info` | GET | 获取用户信息 |

---

## 2. 八字 `/api/bazi`

| 接口 | 方法 | 说明 |
|------|------|------|
| `/api/bazi/full` | GET | 完整八字排盘 |
| `/api/bazi/shensha` | GET | 神煞分析 |
| `/api/bazi/kb` | GET | 知识库查询 |

**八字知识库查询参数:**
```
?type=list                          # 获取所有分类列表
?type=shishen&name=比肩             # 十神
?type=wuxing&name=木                # 五行
?type=tiangan&name=甲                # 天干
?type=dizhi&name=子                 # 地支
?type=changsheng&name=长生          # 十二长生
?type=shensha&name=天乙贵人         # 神煞
?type=nayin&name=海中金             # 纳音五行
?type=geju&name=正官格              # 格局
?type=baishenlun                    # 百神论
?type=tianganhe&name=甲己合         # 天干合
?type=dizhihe&name=子丑合          # 地支六合
?type=dizhichong&name=子午冲        # 六冲
```

---

## 3. 六爻 `/api/liuyao`

| 接口 | 方法 | 说明 |
|------|------|------|
| `/api/liuyao` | GET | 六爻排盘 |
| `/api/liuyao/ai` | GET | 六爻AI解读 |

---

## 4. 万年历 `/api/calendar`

| 接口 | 方法 | 说明 |
|------|------|------|
| `/api/calendar` | GET | 万年历查询 |
| `/api/calendar/range` | GET | 范围查询 |
| `/api/calendar/lunar2solar` | POST | 农历转公历 |

---

## 5. 梅花易数 `/api/meihua`

| 接口 | 方法 | 说明 |
|------|------|------|
| `/api/meihua` | GET | 梅花易数排盘 |

---

## 6. 塔罗牌 `/api/tarot`

| 接口 | 方法 | 说明 |
|------|------|------|
| `/api/tarot` | GET | 塔罗牌抽牌 |

---

## 7. 星座 `/api/astrology`

| 接口 | 方法 | 说明 |
|------|------|------|
| `/api/astrology` | GET | 星座查询 |

---

## 8. 通用工具 `/api/tool`

| 接口 | 方法 | 说明 |
|------|------|------|
| `/api/tool/true-solar` | GET | 真太阳时计算 |
| `/api/tool/china-location` | GET | 中国城市经纬度 |
| `/api/tool/warm` | GET | 暖心话 |
| `/api/tool/poison` | GET | 毒鸡汤 |
| `/api/tool/rainbow` | GET | 彩虹屁 |
| `/api/tool/drunk` | GET | 醉了 |
| `/api/tool/morning` | GET | 早安语录 |
| `/api/tool/night` | GET | 晚安语录 |
| `/api/tool/answer` | GET | 答案之书 |

---

## 9. 今日干支 `/api/today`

| 接口 | 方法 | 说明 |
|------|------|------|
| `/api/today` | GET | 今日干支和宜忌 |

---

## 10. 功能记录

| 接口 | 方法 | 说明 |
|------|------|------|
| `/api/fortune/save` | POST | 保存算命记录 |
| `/api/fortune/rank` | GET | 算命统计排行 |
| `/api/fortune/history` | GET | 获取历史记录（需传openid和type） |
| `/api/yaogua/save` | POST | 保存六爻记录 |
| `/api/feedback` | POST | 提交反馈 |

---

## 11. 管理端 `/admin` `/api/admin`

| 接口 | 方法 | 说明 |
|------|------|------|
| `/admin` | GET | 管理后台页面 |
| `/api/admin/stats` | GET | 统计数据 |
| `/api/admin/users` | GET | 用户列表 |
| `/api/admin/fortune` | GET | 算命记录统计 |
| `/api/admin/yaogua` | GET | 六爻记录 |
| `/api/admin/feedback` | GET | 反馈列表 |

---

## 12. 配置 `/api/config`

| 接口 | 方法 | 说明 |
|------|------|------|
| `/api/config/providers` | GET | AI提供商列表 |
| `/api/config/list` | GET | 配置列表 |
| `/api/config/active` | GET | 当前配置 |
| `/api/config/add` | POST | 添加配置 |
| `/api/config/switch` | POST | 切换配置 |
| `/api/config/delete` | POST | 删除配置 |
| `/api/config/update` | POST | 更新配置 |

---

## 13. WebSocket

| 接口 | 方法 | 说明 |
|------|------|------|
| `/ws` | WS | WebSocket连接 |
| `/api/ws` | WS | WebSocket连接 |

---

## 健康检查

| 接口 | 方法 | 说明 |
|------|------|------|
| `/health` | GET | 服务健康检查 |
