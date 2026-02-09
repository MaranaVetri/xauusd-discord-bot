import os
import discord
import requests
import asyncio
from datetime import datetime, timedelta
import pytz

TOKEN = os.getenv("TOKEN")
CHANNEL_ID = int(os.getenv("CHANNEL_ID"))
API_KEY = os.getenv("API_KEY")
