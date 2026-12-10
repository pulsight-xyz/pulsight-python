import importlib.util
import inspect
import unittest
from pathlib import Path

EXAMPLES = Path(__file__).resolve().parent.parent / "examples"


class ExamplesTest(unittest.TestCase):
    def test_the_quickstart_imports_and_defines_its_coroutine(self):
        spec = importlib.util.spec_from_file_location("quickstart", EXAMPLES / "quickstart.py")
        assert spec is not None and spec.loader is not None
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        self.assertTrue(inspect.iscoroutinefunction(module.main))
