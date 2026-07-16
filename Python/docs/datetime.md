1. Always Use UTC for Storage
python
from datetime import datetime
import pytz

# Get current time in UTC (ALWAYS store this)
utc_now = datetime.now(pytz.UTC)  # ✅ Store THIS in database
print(f"UTC time: {utc_now.isoformat()}")
# Output: 2024-01-15T10:30:00+00:00

3. Store User's Timezone
python
# When user registers/signs in, save their timezone
user_timezone = 'Asia/Kolkata'  # Get this from browser

# Store in database/session
# Then use it everywhere:
def display_time_for_user(utc_time, user_tz_name):
    user_tz = pytz.timezone(user_tz_name)
    return utc_time.astimezone(user_tz).strftime('%I:%M %p, %b %d')

%Y  Year with century: 2024
%y  Year without century: 24
%m  Month (01-12): 01
%B  Full month: January
%b  Abbreviated month: Jan
%d  Day of month (01-31): 15
%A  Full weekday: Monday  
%a  Abbreviated weekday: Mon
%j  Day of year (001-366): 015
%U  Week number (00-53, Sunday week): 02
%W  Week number (00-53, Monday week): 02


%H  Hour (00-23): 14
%I  Hour (01-12): 02
%p  AM/PM: PM
%M  Minute (00-59): 30
%S  Second (00-59): 45
%f  Microsecond (000000-999999): 123456
%z  UTC offset: +0530 (for IST)
%Z  Timezone name: IST

# Common patterns:
formats = {
    "Database": now.strftime("%Y-%m-%d %H:%M:%S"),
    "Filename": now.strftime("%Y%m%d_%H%M%S"),
    "Log timestamp": now.strftime("[%Y-%m-%d %H:%M:%S]"),
    "User-friendly": now.strftime("%A, %B %d at %I:%M %p"),
    "Short date": now.strftime("%d/%m/%Y"),
    "API format": now.strftime("%Y-%m-%dT%H:%M:%S%z"),
    "Chat time": now.strftime("%I:%M %p"),
    "Full with timezone": now.strftime("%Y-%m-%d %H:%M:%S %Z"),
}
