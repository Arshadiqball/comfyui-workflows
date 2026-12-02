import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import comfyui_workflows as m
class T(unittest.TestCase):
    def test_ok(self):
        got = m.check({"prompt": "CLIPTextEncode", "sampler": "KSampler"}, [{"source": "prompt", "target": "sampler"}])
        self.assertEqual(got["links"], 1)
    def test_dangling(self):
        with self.assertRaises(ValueError):
            m.check({"a": "LoadImage"}, [{"source": "a", "target": "missing"}])
    def test_empty(self):
        with self.assertRaises(ValueError):
            m.check({}, [])
