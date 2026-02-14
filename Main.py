import time
import json
import ctypes
from datetime import datetime
import win32gui

# Constants
MAX_DAILY_USAGE = 3 * 60 * 60  # 3 hours in seconds
USAGE_FILE = "usage_data.json"
LOG_FILE = "usage_log.json"

# Load daily usage time
try:
    with open(USAGE_FILE, "r") as f:
        usage_data = json.load(f)
        last_reset = datetime.fromisoformat(usage_data["last_reset"])
        if datetime.now().date() > last_reset.date():
            daily_usage = 0  # New day, reset usage
        else:
            daily_usage = usage_data["daily_usage"]
except FileNotFoundError:
    daily_usage = 0
    last_reset = datetime.now()

session_start = None  # To track when a session starts

print("Tracking screen usage...")

while True:
    # Check if screen is locked
    if win32gui.GetForegroundWindow() == 0:
        # If locked and a session was ongoing, end it
        if session_start:
            session_end = datetime.now()
            session_duration = (session_end - session_start).total_seconds()

            # Log the session
            try:
                with open(LOG_FILE, "r") as f:
                    logs = json.load(f)
            except FileNotFoundError:
                logs = []

            logs.append({
                "start_time": session_start.strftime("%Y-%m-%d %H:%M:%S"),
                "end_time": session_end.strftime("%Y-%m-%d %H:%M:%S"),
                "duration_seconds": session_duration,
            })

            with open(LOG_FILE, "w") as f:
                json.dump(logs, f, indent=4)

            session_start = None  # Reset session start
        time.sleep(1)
    else:
        # Screen is unlocked
        if session_start is None:
            # Start a new session
            session_start = datetime.now()

        # Count time for this session
        daily_usage += 1  # Increment usage time by 1 second

        # Save daily usage data
        with open(USAGE_FILE, "w") as f:
            json.dump({
                "daily_usage": daily_usage,
                "last_reset": str(datetime.now().date())
            }, f)

        # Check if daily limit is reached
        if daily_usage >= MAX_DAILY_USAGE:
            print("Daily limit reached! Locking the screen.")
            
            # Log the session before locking
            if session_start:
                session_end = datetime.now()
                session_duration = (session_end - session_start).total_seconds()

                try:
                    with open(LOG_FILE, "r") as f:
                        logs = json.load(f)
                except FileNotFoundError:
                    logs = []

                logs.append({
                    "start_time": session_start.strftime("%Y-%m-%d %H:%M:%S"),
                    "end_time": session_end.strftime("%Y-%m-%d %H:%M:%S"),
                    "duration_seconds": session_duration,
                })

                with open(LOG_FILE, "w") as f:
                    json.dump(logs, f, indent=4)

            # Lock the screen
            ctypes.windll.user32.LockWorkStation()
            
            # Reset daily usage and sleep for 24 hours
            daily_usage = 0
            with open(USAGE_FILE, "w") as f:
                json.dump({
                    "daily_usage": daily_usage,
                    "last_reset": str(datetime.now().date())
                }, f)
            time.sleep(24 * 60 * 60)  # Wait for 24 hours

    time.sleep(1)  # Check every second
