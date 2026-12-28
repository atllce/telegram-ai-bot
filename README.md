# telegram-ai-bot
grok-based ai bot in telegram

Telegram AI Assistant Bot

An asynchronous Telegram bot built with Python and aiogram 3, powered by cloud LLM inference via Groq API. Features conversational context memory, custom keyboard navigation, and built-in mini-games.

Features

• AI Conversation & Memory: Answers any questions using cloud LLMs and remembers dialogue history per user.
• Context Control: Reset conversation memory anytime using the /reset command.
• Interactive Menu: Custom reply keyboard with quick actions, random jokes, and Telegram dice/darts mini-games.
• Command Menu: Built-in Telegram command list (/start, /reset) for easy navigation.

Tech Stack

• Python 3
• aiogram 3 — asynchronous Telegram Bot API framework
• OpenAI Python SDK — used to connect to the Groq API endpoint

Setup & Installation

1. Clone the repository:bash
git clone https://github.com/atllce/telegram-ai-bot.git
cd telegram-ai-bot
2. Install dependencies:bash
pip install aiogram openai
3. Configure API keys:
Open bot.py and replace the placeholders with your actual credentials:
	• TOKEN — get it from @BotFather in Telegram
	• api_key — get a free API key from Groq Console
4. Run the bot:bash
python bot.py
