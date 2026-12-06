from datetime import datetime, timezone, timedelta
from plugins_func.register import register_function, ToolType, ActionResponse, Action

HARI_ID = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
BULAN_ID = [
    "", "Januari", "Februari", "Maret", "April", "Mei", "Juni",
    "Juli", "Agustus", "September", "Oktober", "November", "Desember",
]

get_time_function_desc = {
    "type": "function",
    "function": {
        "name": "get_time",
        "description": "Mendapatkan informasi jam, hari, dan tanggal saat ini untuk zona waktu Indonesia (WIB, WITA, WIT).",
        "parameters": {
            "type": "object",
            "properties": {
                "timezone_name": {
                    "type": "string",
                    "description": "Zona waktu Indonesia: WIB (UTC+7, default), WITA (UTC+8), atau WIT (UTC+9).",
                }
            },
            "required": [],
        },
    },
}


@register_function("get_time", get_time_function_desc, ToolType.WAIT)
def get_time(timezone_name: str = "WIB"):
    tz_map = {"WIB": 7, "WITA": 8, "WIT": 9}
    tz_key = (timezone_name or "WIB").strip().upper()
    offset = tz_map.get(tz_key, 7)
    now = datetime.now(timezone(timedelta(hours=offset)))
    hari = HARI_ID[now.weekday()]
    bulan = BULAN_ID[now.month]
    text = (
        f"Waktu saat ini adalah {hari}, {now.day} {bulan} {now.year}, "
        f"pukul {now.strftime('%H:%M')} {tz_key}."
    )
    return ActionResponse(Action.REQLLM, text, None)
