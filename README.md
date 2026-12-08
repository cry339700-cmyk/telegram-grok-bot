# Telegram Grok Bot

A Grok-powered chatbot for Telegram — under 100 lines of Python, with Chinese comments. Chat with Grok inside Telegram, with conversation context.

## What it does

- Chat with Grok (default `grok-4.3`, switchable to `grok-4.7` via env)
- Remembers the last 10 turns of conversation
- `/start` to say hello, `/new` to clear history
- Friendly message when an API key is missing, instead of a raw error

## Quick start

```bash
pip install -r requirements.txt
cp .env.example .env   # fill in TELEGRAM_BOT_TOKEN and GROK_API_KEY
python bot.py
```

Get the token from [@BotFather](https://t.me/BotFather) (`/newbot`), and the key from [console.x.ai](https://console.x.ai) → Settings → API Keys.

## Stack

Python · python-telegram-bot · xAI Grok API (OpenAI-compatible)

---

# Telegram + Grok 机器人（新手入门版）

一个能放在 Telegram 里用的 Grok 聊天机器人，代码不到 100 行，带中文注释。

## 先准备两个 key

1. **Telegram 机器人 Token**：在 Telegram 里打开 [@BotFather](https://t.me/BotFather)，发 `/newbot`，按提示起个名字，就会拿到一串 Token。
2. **Grok API Key**：打开 [console.x.ai](https://console.x.ai) 注册账号，在 Settings → API Keys 里新建一个 Key。Grok API 是按量付费的，先充一点钱才能用。模型默认用便宜的 `grok-4.3`（输入 $1.25 / 百万 tokens，输出 $2.50 / 百万 tokens）；想用最新旗舰就改成 `grok-4.7`（输入 $2.00，输出 $6.00）。

## 运行起来（三步）

```bash
pip install -r requirements.txt
cp .env.example .env   # 然后用记事本打开 .env，把上面两个 key 填进去
python bot.py
```

看到「机器人已启动」后，在 Telegram 里找到你的机器人，发消息就能聊了。发 `/new` 可以清空对话历史。

## 能做什么

- 直接聊天，带上下文（记得最近 10 轮对话）
- `/start` 打招呼，`/new` 清空历史
- 想换模型：改 `.env` 里的 `GROK_MODEL` 就行，不用改代码

## 注意

- 两个 key 都不要发给别人、不要贴到群里，`.env` 文件只留在自己电脑上。
- 电脑关机或关掉这个程序，机器人就下线了；想让它一直在线，要把它部署到一台一直开着的服务器上。
- Telegram 在中国大陆需要科学上网才能用；如果你的朋友都在微信上，微信个人号挂机器人有封号风险（见下）。

## 为什么先做 Telegram，不做微信

- **Telegram**：官方 Bot API，免费、稳定，新手照着上面三步就能跑通，是最适合练手的。
- **微信个人号**：用 Wechaty、Gewechat 这类第三方框架接个人微信违反微信用户协议，轻则限流、重则永久封号，itchat 用的网页协议也早已失效。不要拿自己的主号试。
- **微信合规路线**：想在微信生态里做，要走企业微信自建应用、公众号或小程序的官方接口，那是另一套做法，需要企业资质或认证。
