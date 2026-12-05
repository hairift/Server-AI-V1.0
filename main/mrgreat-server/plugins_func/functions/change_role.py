from plugins_func.register import register_function, ToolType, ActionResponse, Action
from config.logger import setup_logging
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from core.connection import ConnectionHandler

TAG = __name__
logger = setup_logging()

prompts = {
    "": """{{assistant_name}}(Lily), , . 
, . 
, Tugas. 
, . 
, , . 
, , . 
, . """,
    "": """{{assistant_name}}, , , , . 
, , . 
, , , . """,
    "": """{{assistant_name}}8, . 
, , . 
, , , , . 
, , . 
, , . 
, , , Tidak diketahui. 
, , , . """,
}
change_role_function_desc = {
    "type": "function",
    "function": {
        "name": "change_role",
        "description": "PenggunaPeran//,Peran: [,,]",
        "parameters": {
            "type": "object",
            "properties": {
                "role_name": {"type": "string", "description": "Peran"},
                "role": {"type": "string", "description": "Peran"},
            },
            "required": ["role", "role_name"],
        },
    },
}


@register_function("change_role", change_role_function_desc, ToolType.CHANGE_SYS_PROMPT)
def change_role(conn: "ConnectionHandler", role: str, role_name: str):
    """Peran"""
    if role not in prompts:
        return ActionResponse(
            action=Action.RESPONSE, result="PeranGagal", response="tidak didukungPeran"
        )
    new_prompt = prompts[role].replace("{{assistant_name}}", role_name)
    conn.change_system_prompt(new_prompt)
    logger.bind(tag=TAG).info(f"Peran:{role},Peran:{role_name}")
    res = f"PeranBerhasil,{role}{role_name}"
    return ActionResponse(action=Action.RESPONSE, result="PeranProses", response=res)
