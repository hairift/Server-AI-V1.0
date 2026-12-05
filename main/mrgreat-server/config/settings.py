import os
import asyncio
from config.config_loader import read_config, get_project_dir, load_config


default_config_file = "config.yaml"
config_file_valid = False


def check_config_file():
    global config_file_valid
    if config_file_valid:
        return
    """
 Konfigurasi, PenggunaFile Konfigurasi
 """
    custom_config_file = get_project_dir() + "data/." + default_config_file
    if not os.path.exists(custom_config_file):
        raise FileNotFoundError(
            "data/.config.yamlBerkas, Silakan File Konfigurasi"
        )

    # APIKonfigurasi
    config = asyncio.run(load_config())
    if config.get("read_config_from_api", False):
        print("APIKonfigurasi")
        old_config_origin = read_config(custom_config_file)
        if old_config_origin.get("selected_module") is not None:
            error_msg = "File KonfigurasiKonsol Web MrGreatKonfigurasiKonfigurasi: \n"
            error_msg += "\n: \n"
            error_msg += "1, Direktoriconfig_from_api.yamlBerkasdata, .config.yaml\n"
            error_msg += "2, KonfigurasiAlamatKunci API\n"
            raise ValueError(error_msg)
    config_file_valid = True
