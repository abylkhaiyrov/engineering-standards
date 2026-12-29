import os
import sys
import unittest

sys.path.insert(0, os.getcwd())


class Outcomes(unittest.TestResult):
    def __init__(self):
        super().__init__()
        self.passed = {}

    def startTest(self, test):
        super().startTest(test)
        self.passed[test._testMethodName] = True

    def _fail(self, test):
        self.passed[test._testMethodName] = False

    def addError(self, test, err):
        super().addError(test, err)
        if hasattr(test, "_testMethodName"):
            self._fail(test)

    def addFailure(self, test, err):
        super().addFailure(test, err)
        self._fail(test)

    def addSkip(self, test, reason):
        super().addSkip(test, reason)
        self._fail(test)

    def addSubTest(self, test, subtest, err):
        super().addSubTest(test, subtest, err)
        if err is not None:
            self._fail(test)


if __name__ == "__main__":
    outcomes = Outcomes()
    unittest.defaultTestLoader.discover(".", pattern="test_hidden*.py", top_level_dir=".").run(outcomes)
    for trace in [*outcomes.errors, *outcomes.failures]:
        print(trace[1])
    for name, passed in outcomes.passed.items():
        print("PASS" if passed else "FAIL", name)
