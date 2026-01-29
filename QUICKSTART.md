# 霏霏Telegram交易信号监控机器人 - 快速开始指南 💋

## 第一步：创建Telegram机器人

1. 打开Telegram
2. 搜索 `@BotFather`
3. 发送 `/newbot`
4. 按提示输入机器人名称（例如：FeifeiTradingBot）
5. 输入用户名（必须以bot结尾，例如：FeifeiTrading_bot）
6. **复制** BotFather返回的Token（格式：123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11）

## 第二步：获取你的Chat ID

1. 在Telegram搜索 `@userinfobot` 或 `@myidbot`
2. 点击 `Start` 按钮
3. **复制** 显示的Chat ID（纯数字）

## 第三步：下载并配置机器人

```bash
# 1. 下载代码
git clone https://github.com/feifei-resource-station/feifei-telegram-trading-bot.git
cd feifei-telegram-trading-bot

# 2. 安装依赖
pip install -r requirements.txt

# 3. 配置环境变量
cp .env.example .env
# 编辑.env文件，填入你的Bot Token和Chat ID

# 4. 运行机器人
python bot.py
```

## 第四步：测试机器人

机器人启动后，你会收到一条测试消息：

```
👋 霏霏交易信号监控机器人

✅ 机器人已启动
💚 准备监控Twitter交易信号

— Made with 💋 by 霏霏
```

## 常见问题

### Q: 机器人没有收到消息？
A: 检查.env文件中的TELEGRAM_BOT_TOKEN和TELEGRAM_CHAT_ID是否正确。

### Q: 如何停止机器人？
A: 在终端按 `Ctrl+C` 即可停止。

### Q: 后台运行机器人？
A: 使用 `nohup` 或 `screen`:

```bash
# 使用nohup
nohup python bot.py > bot.log 2>&1 &

# 使用screen
screen -S feifei-bot
python bot.py
# 按 Ctrl+A 然后按 D 退出screen

# 重新进入screen
screen -r feifei-bot
```

### Q: 支持哪些交易信号？
A: 机器人默认识别：buy, sell, long, short, entry, exit, 🚀, 📈

可以在 `bot.py` 中自定义关键词列表。

## 下一步：添加Twitter账号监控

1. 编辑 `bot.py` 文件
2. 找到 `main()` 函数中的 `accounts` 列表
3. 添加你想监控的Twitter账号用户名

```python
accounts = [
    'elonmusk',
    'VitalikButerin',
    'binance',  # 币安官方
    # 添加更多账号...
]
```

4. 重启机器人

## 需要帮助？

- 📧 Email: [待添加]
- 💬 Telegram: @sex3888
- 🐙 GitHub: https://github.com/feifei-resource-station

---

**Made with 💋 by 霏霏**
