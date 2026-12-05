"""Regression tests for the importer's source-format preflight."""
import unittest
from pathlib import Path

from export import validate_supported_sources


class SupportedSourcesTest(unittest.TestCase):
    def test_supported_inputs(self):
        validate_supported_sources({
            "notes.txt": ("client", Path("notes.txt")),
            "metadata.json": ("client", Path("metadata.json")),
        })

    def test_unknown_inputs_are_reported_together(self):
        with self.assertRaisesRegex(ValueError, r"unsupported data file\(s\): a\.unknown, z\.unknown$"):
            validate_supported_sources({
                "z.unknown": ("client", Path("z.unknown")),
                "notes.txt": ("client", Path("notes.txt")),
                "a.unknown": ("client", Path("a.unknown")),
            })


if __name__ == "__main__":
    unittest.main()
