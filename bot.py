# Telegram + Grok 聊天机器人（新手入门版）
# 用法：先复制 .env.example 改名成 .env，填好两个 key，再运行 python bot.py
# 需要的两个 key：
#   TELEGRAM_BOT_TOKEN —— 在 Telegram 里找 @BotFather，新建机器人拿到
#   XAI_API_KEY        —— 在 console.x.ai 注册账号、充值后拿到
# 依赖安装：pip install -r requirements.txt

import os
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from openai import OpenAI

load_dotenv()  # 从 .env 文件读配置

# Grok API 和 OpenAI 是同一套接口格式，只需要把地址换成 xAI 的
# 注意：client 不在这里创建，等 main() 里确认 key 填好了再创建，
# 否则没填 key 就直接运行会报一串看不懂的错误
client = None
# 默认用便宜的 grok-4.3（输入 $1.25 / 百万 tokens，输出 $2.50 / 百万 tokens）
# 想用最新的旗舰模型就改成 grok-4.7（输入 $2.00，输出 $6.00）
MODEL = os.environ.get("GROK_MODEL", "grok-4.3")

# 每个聊天单独记对话历史，最多保留最近 10 轮，超了就把最早的删掉
histories: dict[int, list[dict]] = {}
MAX_HISTORY = 10


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """用户发 /start 时打招呼。"""
    await update.message.reply_text(
        "你好，我是 Grok 机器人，直接发消息跟我聊天就行。\n"
        "发 /new 可以清空对话历史，重新开始。"
    )


async def new_chat(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """用户发 /new 时清空这个聊天的历史。"""
    histories.pop(update.effective_chat.id, None)
    await update.message.reply_text("对话历史已清空，我们重新开始吧。")


async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """收到普通消息：发给 Grok，拿到回答再发回来。"""
    chat_id = update.effective_chat.id
    user_text = update.message.text

    history = histories.setdefault(chat_id, [])
    history.append({"role": "user", "content": user_text})
    history[:] = history[-MAX_HISTORY * 2:]  # 只留最近 10 轮

    await context.bot.send_chat_action(chat_id=chat_id, action="typing")

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=history,
        )
        reply = response.choices[0].message.content
    except Exception as e:  # 比如 key 错了、没钱了、网络不通
        await update.message.reply_text(f"调用 Grok 出错了：{e}")
        history.pop()  # 出错的这条不记进历史
        return

    history.append({"role": "assistant", "content": reply})
    await update.message.reply_text(reply)


def main() -> None:
    global client
    token = os.environ.get("TELEGRAM_BOT_TOKEN")
    if not token:
        raise SystemExit("没找到 TELEGRAM_BOT_TOKEN，请先在 .env 里填好。")
    if not os.environ.get("XAI_API_KEY"):
        raise SystemExit("没找到 XAI_API_KEY，请先在 .env 里填好。")

    client = OpenAI(
        base_url="https://api.x.ai/v1",
        api_key=os.environ["XAI_API_KEY"],
    )

    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("new", new_chat))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, chat))
    print("机器人已启动，在 Telegram 里给它发消息试试。按 Ctrl+C 停止。")
    app.run_polling()


if __name__ == "__main__":
    main()
