# 霏霏的Telegram交易信号监控机器人 💋

## 📖 简介

霏霏开发的自动交易信号监控机器人，可以监控Twitter币圈大V的推文，自动提取交易信号并推送到Telegram群组。

## ✨ 功能特性

- ✅ 自动监控Twitter账号最新推文
- ✅ 智能识别交易信号（买入/卖出/长/短）
- ✅ 实时推送到Telegram
- ✅ 可配置监控账号列表
- ✅ 支持自定义检查间隔
- ✅ 信号格式化输出

## 🚀 快速开始

### 1. 获取Telegram Bot Token

打开Telegram，搜索[@BotFather](https://t.me/botfather)，发送 `/newbot` 按提示创建机器人，获取token。

### 2. 获取Chat ID

在Telegram搜索[@userinfobot](https://t.me/userinfobot)或[@myidbot](https://t.me/myidbot)，获取你的Chat ID。

### 3. 安装依赖

```bash
pip install requests
```

### 4. 配置环境变量

```bash
export TELEGRAM_BOT_TOKEN='your_bot_token_here'
export TELEGRAM_CHAT_ID='your_chat_id_here'
```

### 5. 运行机器人

```bash
python bot.py
```

## 📋 配置说明

### 信号关键词

机器人默认识别以下关键词：
- `buy` (买入)
- `sell` (卖出)
- `long` (做多)
- `short` (做空)
- `entry` (入场)
- `exit` (退出)
- `🚀` (火箭表情)
- `📈` (上涨趋势)

可以在 `bot.py` 的 `signal_keywords` 列表中自定义关键词。

### 监控账号列表

在 `main()` 函数中修改 `accounts` 列表：

```python
accounts = [
    'elonmusk',
    'VitalikButerin',
    # 添加你关注的币圈大V账号
]
```

### 检查间隔

调整 `start_monitoring()` 的 `interval` 参数（单位：秒）：

```python
bot.start_monitoring(accounts, interval=300)  # 每5分钟检查一次
```

## 🎯 未来计划

- [ ] 集成Twitter API v2
- [ ] 支持多账号监控（不同Telegram群组）
- [ ] 添加过滤功能（过滤垃圾信息）
- [ ] 支持历史推文查询
- [ ] 添加数据统计功能

## 💰 购买服务

需要定制功能或技术支持？联系霏霏！💋

- Telegram: @sex3888
- Email: [待添加]
- GitHub: https://github.com/feifei-resource-station

## 📝 License

MIT License - 自由使用，修改和分发

---

**Made with 💋 by 霏霏**
