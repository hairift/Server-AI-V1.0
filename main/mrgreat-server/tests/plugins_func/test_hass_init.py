"""append_devices_to_prompt: devices Daftar. 

config.yaml Konsol Web MrGreatDaftar, 
can only concatenate str (not "list") to str, Perangkat, entity_id. 
"""
import pytest

import plugins_func.functions.hass_state  # noqa: F401 Daftar hass_state , module_func_map
from plugins_func.functions.hass_init import append_devices_to_prompt, initialize_hass_handler

HEADER = "\nPerangkatDaftar(, Perangkat, entity_id), homeassistant\n"
BASE_PROMPT = "MrGreat. "


class FakeDialogue:
    def __init__(self):
        self.system_messages = []

    def update_system_message(self, prompt):
        self.system_messages.append(prompt)


class FakeConn:
    def __init__(self, plugin, source="home_assistant", functions=("hass_get_state", "hass_set_state")):
        self.intent_type = "function_call"
        self.config = {
            "selected_module": {"Intent": "function_call"},
            "Intent": {"function_call": {"functions": list(functions)}},
            "plugins": {source: plugin},
        }
        self.prompt = BASE_PROMPT
        self.dialogue = FakeDialogue()


def _plugin(**extra):
    return {"base_url": "http://homeassistant.local:8123", "api_key": "test-token", **extra}


def test_list_devices_one_per_line():
    conn = FakeConn(_plugin(devices=[
        ",,switch.toy_lamp",
        " ,,switch.desk_lamp ",
        "",
    ]))
    append_devices_to_prompt(conn)
    expected = BASE_PROMPT + HEADER + ",,switch.toy_lamp\n,,switch.desk_lamp\n"
    assert conn.prompt == expected
    assert conn.dialogue.system_messages == [expected]


def test_string_devices_kept_as_is():
    # Konsol Web MrGreat HA Dokumen
    devices = ",,switch.toy_lamp;\n,,switch.desk_lamp;"
    conn = FakeConn(_plugin(devices=devices))
    append_devices_to_prompt(conn)
    assert conn.prompt == BASE_PROMPT + HEADER + devices + "\n"


def test_mobile_console_hass_state_list():
    # Konsol Web MrGreatKonfigurasi hass_state; array Daftar
    conn = FakeConn(_plugin(devices=[",,switch.toy_lamp"]), source="hass_state")
    append_devices_to_prompt(conn)
    assert conn.prompt.endswith(HEADER + ",,switch.toy_lamp\n")


def test_module_name_in_functions():
    # functions hass_state(config.yaml ), 
    conn = FakeConn(_plugin(devices=[",,switch.toy_lamp"]), functions=("hass_state",))
    append_devices_to_prompt(conn)
    assert conn.prompt.endswith(HEADER + ",,switch.toy_lamp\n")


@pytest.mark.parametrize("plugin", [_plugin(), _plugin(devices=None), _plugin(devices=[])])
def test_missing_or_empty_devices_does_not_raise(plugin):
    conn = FakeConn(plugin)
    append_devices_to_prompt(conn)
    assert conn.prompt == BASE_PROMPT + HEADER + "\n"


def test_without_hass_functions_prompt_unchanged():
    conn = FakeConn(_plugin(devices=[",,switch.toy_lamp"]), functions=("get_weather",))
    append_devices_to_prompt(conn)
    assert conn.prompt == BASE_PROMPT
    assert conn.dialogue.system_messages == []


def test_initialize_hass_handler_without_api_key_does_not_crash():
    """Konfigurasi api_key , Inisialisasi TypeError . 

 check_model_key ``"" in modelKey``, modelKey None 
 TypeError, HA Inisialisasi(hass_state / hass_play_music )
 . 
 """
    conn = FakeConn(_plugin())
    conn.config["plugins"]["home_assistant"].pop("api_key")
    conn.load_function_plugin = True

    ha_config = initialize_hass_handler(conn)

    assert ha_config["base_url"] == "http://homeassistant.local:8123"
    assert ha_config["api_key"] is None
