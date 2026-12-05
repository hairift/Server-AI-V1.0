from config.logger import setup_logging
from enum import Enum

TAG = __name__

logger = setup_logging()


class ToolType(Enum):
    NONE = (1, ", ")
    WAIT = (2, ", ")
    CHANGE_SYS_PROMPT = (3, "Ubah, Peran")
    SYSTEM_CTL = (
        4,
        ", , Keluar, , connParameter",
    )
    IOT_CTL = (5, "IOTPerangkat, connParameter")
    MCP_CLIENT = (6, "MCPKlien")

    def __init__(self, code, message):
        self.code = code
        self.message = message


class Action(Enum):
    ERROR = (-1, "Kesalahan")
    NOTFOUND = (0, "")
    NONE = (1, "")
    RESPONSE = (2, "")
    REQLLM = (3, "Permintaanllm")
    RECORD = (4, ", LLM")

    def __init__(self, code, message):
        self.code = code
        self.message = message


class ActionResponse:
    def __init__(self, action: Action, result=None, response=None):
        self.action = action  # Tipe
        self.result = result  # Hasil
        self.response = response  # 


class FunctionItem:
    def __init__(self, name, description, func, type):
        self.name = name
        self.description = description
        self.func = func
        self.type = type


class DeviceTypeRegistry:
    """PerangkatTipeDaftar, IOTPerangkatTipe"""

    def __init__(self):
        self.type_functions = {}  # type_signature -> {func_name: FunctionItem}

    def generate_device_type_id(self, descriptor):
        """PerangkatDeskripsiTipeID"""
        properties = sorted(descriptor["properties"].keys())
        methods = sorted(descriptor["methods"].keys())
        # PerangkatTipe
        type_signature = (
            f"{descriptor['name']}:{','.join(properties)}:{','.join(methods)}"
        )
        return type_signature

    def get_device_functions(self, type_id):
        """AmbilPerangkatTipe"""
        return self.type_functions.get(type_id, {})

    def register_device_type(self, type_id, functions):
        """DaftarPerangkatTipe"""
        if type_id not in self.type_functions:
            self.type_functions[type_id] = functions


# InisialisasiDaftarKamus
all_function_registry = {}
# -> Daftar, 
module_func_map = {}


def register_function(name, desc, type=None):
    """DaftarDaftarKamus

 Thread, asyncio API; 
 (httpx, await)Silakan async def. 
 """

    def decorator(func):
        all_function_registry[name] = FunctionItem(name, desc, func, type)
        # , expand Konfigurasi
        module_name = func.__module__.split(".")[-1]
        module_func_map.setdefault(module_name, []).append(name)
        logger.bind(tag=TAG).debug(f" '{name}' Muat, Daftar")
        return func

    return decorator


def register_device_function(name, desc, type=None):
    """DaftarPerangkatDaftarKamus"""

    def decorator(func):
        logger.bind(tag=TAG).debug(f"Perangkat '{name}' Muat")
        return func

    return decorator


class FunctionRegistry:
    def __init__(self):
        self.function_registry = {}
        self.logger = setup_logging()

    def register_function(self, name, func_item=None):
        # func_item, Daftar
        if func_item:
            self.function_registry[name] = func_item
            self.logger.bind(tag=TAG).debug(f" '{name}' DaftarBerhasil")
            return func_item

        # all_function_registry
        func = all_function_registry.get(name)
        if not func:
            self.logger.bind(tag=TAG).error(f" '{name}' ")
            return None
        self.function_registry[name] = func
        self.logger.bind(tag=TAG).debug(f" '{name}' DaftarBerhasil")
        return func

    def unregister_function(self, name):
        # , 
        if name not in self.function_registry:
            self.logger.bind(tag=TAG).error(f" '{name}' ")
            return False
        self.function_registry.pop(name, None)
        self.logger.bind(tag=TAG).info(f" '{name}' Berhasil")
        return True

    def get_function(self, name):
        return self.function_registry.get(name)

    def get_all_functions(self):
        return self.function_registry

    def get_all_function_desc(self):
        return [func.description for _, func in self.function_registry.items()]
