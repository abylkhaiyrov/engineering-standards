"""Run the given test files with unittest, wherever they are."""
import importlib.util
import os
import sys
import types
import unittest

sys.path.insert(0, os.getcwd())
suite = unittest.TestSuite()
packages = {}
for number, name in enumerate(sys.argv[1:]):
    folder = os.path.dirname(os.path.abspath(name))
    sys.path.insert(1, folder)
    label = f"agent_test_{number}"
    if folder != os.getcwd():
        # A stand-in package per folder, so a folder named like a standard module stays usable.
        if folder not in packages:
            package = types.ModuleType(f"agent_tests_{len(packages)}")
            package.__path__ = [folder]
            sys.modules[package.__name__] = packages[folder] = package
        label = f"{packages[folder].__name__}.{label}"
    spec = importlib.util.spec_from_file_location(label, name)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)  # an import error fails the run
    suite.addTests(unittest.defaultTestLoader.loadTestsFromModule(module))
sys.exit(0 if unittest.TextTestRunner(verbosity=1).run(suite).wasSuccessful() else 1)
