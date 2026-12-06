import importlib
import pkgutil
from config.logger import setup_logging

TAG = __name__

logger = setup_logging()

def auto_import_modules(package_name):
    """
 . 

 Args:
 package_name (str): Nama, 'functions'. 
 """
    # AmbilPath
    package = importlib.import_module(package_name)
    package_path = package.__path__

    # 
    for _, module_name, _ in pkgutil.iter_modules(package_path):
        full_module_name = f"{package_name}.{module_name}"
        try:
            importlib.import_module(full_module_name)
        except Exception as e:
            logger.bind(tag=TAG).warning(f"Plugin opsional '{full_module_name}' dilewati: {e}")