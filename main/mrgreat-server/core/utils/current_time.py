"""
Waktu
WaktuAmbil
"""

import cnlunar
from datetime import datetime

WEEKDAY_MAP = {
    "Monday": "",
    "Tuesday": "", 
    "Wednesday": "",
    "Thursday": "",
    "Friday": "",
    "Saturday": "",
    "Sunday": "",
}


def get_current_time() -> str:
    """
 AmbilWaktu (Format: HH:MM)
 """
    return datetime.now().strftime("%H:%M")


def get_current_date() -> str:
    """
 Ambil (Format: YYYY-MM-DD)
 """
    return datetime.now().strftime("%Y-%m-%d")


def get_current_weekday() -> str:
    """
 Ambil
 """
    now = datetime.now()
    return WEEKDAY_MAP[now.strftime("%A")]


def get_current_lunar_date() -> str:
    """
 Ambil
 """
    try:
        now = datetime.now()
        today_lunar = cnlunar.Lunar(now, godType="8char")
        return "%s%s%s" % (
            today_lunar.lunarYearCn,
            today_lunar.lunarMonthCn[:-1],
            today_lunar.lunarDayCn,
        )
    except Exception:
        return "AmbilGagal"


def get_current_time_info() -> tuple:
    """
 AmbilWaktu
 : (Waktu, , , )
 """
    current_time = get_current_time()
    today_date = get_current_date()
    today_weekday = get_current_weekday()
    lunar_date = get_current_lunar_date()
    
    return current_time, today_date, today_weekday, lunar_date
