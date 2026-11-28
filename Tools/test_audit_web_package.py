import tempfile
import unittest
from pathlib import Path
import zipfile
from audit_web_package import audit

class WebAuditTests(unittest.TestCase):
    def make(self, extra=()):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        path = Path(directory.name) / "game.zip"
        with zipfile.ZipFile(path, "w") as z:
            for name in ["index.html", "Build/game.loader.js", "Build/game.framework.js", "Build/game.wasm", "Build/game.data", *extra]:
                z.writestr(name, b"test")
        return path

    def test_valid_shape(self):
        report = audit(self.make())
        self.assertTrue(report["itch_default_limits_pass"])
        self.assertTrue(report["crazygames_basic_no_sdk_size_pass"])
        self.assertFalse(report["public_launch_approved"])

    def test_count_limit(self):
        report = audit(self.make([f"Extra/{i}" for i in range(996)]))
        self.assertFalse(report["itch_default_limits_pass"])

    def test_path_limit(self):
        self.assertFalse(audit(self.make(["Extra/" + "a" * 241]))["itch_default_limits_pass"])

    def test_unsafe_path(self):
        with self.assertRaises(ValueError):
            audit(self.make(["../escape"]))

    def test_case_collision(self):
        with self.assertRaises(ValueError):
            audit(self.make(["Index.html"]))

if __name__ == "__main__":
    unittest.main()
