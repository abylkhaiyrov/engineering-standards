"""Run the given test files with unittest, wherever they are."""
import importlib.util
import os
import sys
import unittest

sys.path.insert(0, os.getcwd())
suite = unittest.TestSuite()
for number, name in enumerate(sys.argv[1:]):
    sys.path.insert(1, os.path.dirname(os.path.abspath(name)))
    spec = importlib.util.spec_from_file_location(f"agent_test_{number}", name)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)  # an import error fails the run
    suite.addTests(unittest.defaultTestLoader.loadTestsFromModule(module))
sys.exit(0 if unittest.TextTestRunner(verbosity=1).run(suite).wasSuccessful() else 1)
