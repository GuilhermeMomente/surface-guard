
import importlib, pkgutil
from checks.base import BaseCheck

def load_plugins():
    plugins = []
    for m in pkgutil.iter_modules(['checks/plugins']):
        mod = importlib.import_module(f"checks.plugins.{m.name}")
        for o in mod.__dict__.values():
            if isinstance(o, type) and issubclass(o, BaseCheck) and o is not BaseCheck:
                plugins.append(o())
    return plugins
