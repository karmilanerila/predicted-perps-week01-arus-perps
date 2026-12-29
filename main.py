import os
import shutil
import sys

os.makedirs("/output", exist_ok=True)
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "PREDICTED.json")
if os.path.exists(src):
    shutil.copyfile(src, "/output/PREDICTED.json")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "python"))
import bot

raise SystemExit(bot.main())
