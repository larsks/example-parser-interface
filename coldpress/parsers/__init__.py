import importlib
import pkgutil
import inspect

from .base import BaseParser


def load_parsers() -> dict[str, BaseParser]:
    parsers: dict[str, BaseParser] = {}

    # Iterate over all modules in the current package
    for _, module_name, _ in pkgutil.iter_modules(__path__):
        if module_name == "base":
            continue

        # Import the module
        module = importlib.import_module(f".{module_name}", package=__name__)

        # Find all classes in the module that inherit from BaseParser
        for name, obj in inspect.getmembers(module, inspect.isclass):
            if issubclass(obj, BaseParser) and obj is not BaseParser:
                parsers[name] = obj()

    return parsers
