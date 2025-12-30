import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

CITIES = ["Варшава", "Киев"]
ROOMS = ["1", "2", "3", "4+"]
