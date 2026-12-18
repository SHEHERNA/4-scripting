
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

# Check whether the user provided a name
if len(sys.argv) < 2:
    print("Usage: python3 hello.py <name>")
    sys.exit(1)

# Get the name
name = sys.argv[1]

# Get current date and time in Indian timezone
current_time = datetime.now().astimezone(ZoneInfo("Asia/Kolkata"))

# Format the date, time, and timezone
formatted_time = current_time.strftime("%Y-%m-%d %H:%M:%S %Z")

# Display greeting
print(f"Hello {name}, right now the time is {formatted_time}")
