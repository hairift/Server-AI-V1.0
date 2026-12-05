from config.logger import setup_logging
from core.utils.util import check_model_key
from plugins_func.register import module_func_map

TAG = __name__
logger = setup_logging()


def _expand_module_names(funcs):
    """ functions Daftar( hass_state), Muat. """
    expanded = []
    for name in funcs:
        expanded.extend(module_func_map.get(name, [name]))
    return expanded


def _devices_text(devices) -> str:
    """ devices Konfigurasi. 

 config.yaml Konsol Web MrGreatDaftar, ",Perangkat,entity_id", ; 
 Konsol Web MrGreat HA Dokumen, ; ( None). 
 """
    if isinstance(devices, (list, tuple)):
        return "\n".join(
            str(d).strip() for d in devices if d is not None and str(d).strip()
        )
    return devices if isinstance(devices, str) else ""


def _hass_plugin_config(plugins_config: dict) -> dict:
    """ HA Konfigurasi: config.yaml home_assistant, Konsol Web MrGreat hass_state. """
    for key in ("home_assistant", "hass_state"):
        cfg = plugins_config.get(key)
        if cfg:
            return cfg
    return {}


def append_devices_to_prompt(conn):
    if conn.intent_type == "function_call":
        funcs = _expand_module_names(
            conn.config["Intent"][conn.config["selected_module"]["Intent"]].get(
                "functions", []
            )
        )

        if "hass_get_state" in funcs or "hass_set_state" in funcs:
            prompt = "\nPerangkatDaftar(, Perangkat, entity_id), homeassistant\n"
            plugin_config = _hass_plugin_config(conn.config.get("plugins", {}))
            deviceStr = _devices_text(plugin_config.get("devices", ""))
            conn.prompt += prompt + deviceStr + "\n"
            # Perbarui
            conn.dialogue.update_system_message(conn.prompt)


def initialize_hass_handler(conn):
    ha_config = {}
    if not conn.load_function_plugin:
        return ha_config

    plugin_config = _hass_plugin_config(conn.config.get("plugins", {}))
    if not plugin_config:
        return ha_config

    ha_config["base_url"] = plugin_config.get("base_url")
    ha_config["api_key"] = plugin_config.get("api_key")

    # APIKunci API
    model_key_msg = check_model_key("home_assistant", ha_config.get("api_key"))
    if model_key_msg:
        logger.bind(tag=TAG).error(model_key_msg)

    return ha_config
