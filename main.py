import discord
import os
import json
import random
import threading
import traceback
import re
from discord import app_commands
from typing import Literal,Optional

TOKEN = os.environ.get("DISCORD_TOKEN")
if not TOKEN:
    raise RuntimeError("DISCORD_TOKENが設定されていません")

