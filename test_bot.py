#!/usr/bin/env python3
"""
霏霏的Telegram交易信号监控机器人 - 测试版
功能：测试机器人连接，发送测试消息
作者：霏霏
"""

import os
import requests
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

TOKEN = '8528919823:AAGv3A8ZvpKLdaBkw9ntMofJuwIRyms8JkU'

def send_message(chat_id, text):
    """发送消息"""
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    data = {
        'chat_id': chat_id,
        'text': text,
        'parse_mode': 'Markdown'
    }

    response = requests.post(url, json=data, timeout=10)
    result = response.json()

    if result.get('ok'):
        logger.info(f"✅ 消息发送成功！")
        return True
    else:
        logger.error(f"❌ 消息发送失败: {result}")
        return False

def get_updates():
    """获取最新消息（用于获取chat_id）"""
    url = f"https://api.telegram.org/bot{TOKEN}/getUpdates"
    response = requests.get(url, timeout=10)
    result = response.json()

    if result.get('ok') and result['result']:
        latest = result['result'][-1]
        chat_id = latest['message']['chat']['id']
        logger.info(f"✅ 找到Chat ID: {chat_id}")
        return chat_id
    else:
        logger.info("⏳ 还没有收到消息，请先给机器人发一条消息")
        return None

if __name__ == '__main__':
    print("=" * 50)
    print("💋 霏霏Telegram机器人测试")
    print("=" * 50)

    # 获取Chat ID
    print("\n📡 等待消息以获取Chat ID...")
    print("💡 请在Telegram中搜索 @FeifeiTrading_bot 或使用机器人用户名发送消息")

    chat_id = get_updates()

    if chat_id:
        print(f"\n✅ Chat ID: {chat_id}")

        # 发送测试消息
        message = """👋 霏霏交易信号监控机器人

✅ 机器人已连接成功！
💚 准备监控Twitter交易信号

---

📊 功能:
• 监控Twitter币圈大V
• 智能识别交易信号
• 实时推送到Telegram

— Made with 💋 by 霏霏"""

        print("\n📤 发送测试消息...")
        if send_message(chat_id, message):
            print("\n🎉 测试成功！机器人已就绪！")
        else:
            print("\n❌ 测试失败，请检查错误信息")
    else:
        print("\n❌ 无法获取Chat ID")
        print("💡 请先给机器人发一条消息，例如：/start")
