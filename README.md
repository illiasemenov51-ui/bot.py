🏠 Real Estate Search Telegram Bot

This Telegram bot helps users find real estate properties quickly and easily.
It allows users to search for apartments or houses for rent or sale based on selected criteria and receive relevant listings directly in Telegram.

✨ Features

🔍 Search for real estate properties

🏘 Find apartments and houses for rent or sale

💬 Easy interaction via Telegram

⚡ Fast and user-friendly interface

⚙️ Installation
1. Clone the repository
git clone https://github.com/your-username/your-repo.git
cd your-repo

2. Create a virtual environment (venv)
python -m venv venv


Activate it:

macOS / Linux

source venv/bin/activate


Windows

venv\Scripts\activate

🔐 Environment Variables (.env)

Create a .env file in the root directory of the project.

Example .env file:
TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here


⚠️ Important:
Do not commit the .env file to GitHub.
Make sure it is added to .gitignore.

Example .gitignore:
.env
venv/

▶️ Run the Bot
python bot.py  / python3 bot.py

🧰 Technologies Used

Python

Telegram Bot API

Virtual Environment (venv)

python-dotenv
