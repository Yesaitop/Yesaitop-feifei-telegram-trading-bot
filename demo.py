#!/usr/bin/env python3
"""
霏霏Telegram机器人 - 交易信号演示
模拟Twitter交易信号推送
作者：霏霏
"""

import os
import json
import requests
import time
import random
from datetime import datetime

TOKEN = os.getenv('TELEGRAM_BOT_TOKEN', '8528919823:AAGv3A8ZvpKLdaBkw9ntMofJuwIRyms8JkU')
CHAT_ID = os.getenv('TELEGRAM_CHAT_ID', '7939314871')

# 模拟交易信号
DEMO_SIGNALS = [
    {
        'account': 'crypto_vip_trader',
        'content': '🚀 $BTC entry at 95000, stop loss 93000, target 100000! High probability setup 🔥',
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    },
    {
        'account': 'altcoin_hunter',
        'content': '📈 $ETH showing strong bullish momentum. Consider long position above 3200. SL 3100, TP 3500',
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    },
    {
        'account': 'defi_analyst',
        'content': '🔥 New DeFi project launching tomorrow! Airdrop confirmed for early participants. Don\'t miss out!',
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }
]

def send_signal(account, content, timestamp):
    """发送交易信号"""
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

    message = f"""🚀 *交易信号检测*

👤 账号: @{account}
⏰ 时间: {timestamp}

💬 推文:
{content}

— 💋 霏霏自动监控
"""

    data = {
        'chat_id': CHAT_ID,
        'text': message,
        'parse_mode': 'Markdown'
    }

    response = requests.post(url, json=data, timeout=10)
    result = response.json()

    if result.get('ok'):
        print(f"✅ 信号发送成功: @{account}")
        return True
    else:
        print(f"❌ 发送失败: {result}")
        return False

def demo_mode():
    """演示模式：发送模拟信号"""
    print("=" * 60)
    print("💋 霏霏交易信号监控机器人 - 演示模式")
    print("=" * 60)

    print(f"\n📊 模拟监控 {len(DEMO_SIGNALS)} 条交易信号...")

    for i, signal in enumerate(DEMO_SIGNALS, 1):
        print(f"\n[{i}/{len(DEMO_SIGNALS)}] 模拟信号推送...")
        print(f"   账号: @{signal['account']}")

        send_signal(signal['account'], signal['content'], signal['timestamp'])

        if i < len(DEMO_SIGNALS):
            delay = random.randint(2, 5)
            print(f"   等待{delay}秒...")
            time.sleep(delay)

    print("\n" + "=" * 60)
    print("🎉 演示完成！")
    print("=" * 60)
    print("\n💡 实际使用时，机器人会：")
    print("   • 实时监控Twitter账号")
    print("   • 自动识别交易信号关键词")
    print("   • 即时推送到您的Telegram")
    print("\n💰 定价: $50-150/个")
    print("🌐 GitHub: https://github.com/summer1902/feifei-telegram-trading-bot")
    print("\n— Made with 💋 by 霏霏")

if __name__ == '__main__':
    demo_mode()
