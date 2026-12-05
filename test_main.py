#!/usr/bin/env python3
"""Tests for main.py (news-image-20261205 v5). Pure stdlib; run with:
    python3 test_main.py
"""
import hashlib
import importlib.util
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))


def load_main():
    spec = importlib.util.spec_from_file_location(
        "entry_main", os.path.join(HERE, "main.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestMain(unittest.TestCase):
    def test_entry_png_valid(self):
        mod = load_main()
        width, height, size = mod.validate_png(os.path.join(HERE, "entry.png"))
        self.assertEqual((width, height), (1024, 1024))
        self.assertLessEqual(size, 1_048_576)

    def test_entry_png_signature(self):
        with open(os.path.join(HERE, "entry.png"), "rb") as fh:
            head = fh.read(8)
        self.assertEqual(head, b"\x89PNG\r\n\x1a\n")

    def test_validate_rejects_bad_file(self):
        mod = load_main()
        with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as tf:
            tf.write(b"not a png at all")
            bad = tf.name
        try:
            with self.assertRaises(ValueError):
                mod.validate_png(bad)
        finally:
            os.unlink(bad)

    def test_clean_dir_run_deterministic(self):
        """Run main.py twice from a clean directory; outputs identical."""
        digests = []
        for _ in range(2):
            tmp = tempfile.mkdtemp()
            try:
                for name in ("main.py", "entry.png"):
                    shutil.copy(os.path.join(HERE, name),
                                os.path.join(tmp, name))
                out = os.path.join(tmp, "out")
                os.makedirs(out)
                # main.py prefers /output; emulate the grader path by
                # running it with a sandboxed copy of the module that
                # writes to the temp dir instead.
                code = open(os.path.join(tmp, "main.py")).read()
                code = code.replace('out_dir = "/output"',
                                    'out_dir = %r' % out)
                run_path = os.path.join(tmp, "run_main.py")
                with open(run_path, "w") as fh:
                    fh.write(code)
                proc = subprocess.run([sys.executable, run_path],
                                      capture_output=True, text=True)
                self.assertEqual(proc.returncode, 0, proc.stderr)
                with open(os.path.join(out, "entry.png"), "rb") as fh:
                    digests.append(hashlib.sha256(fh.read()).hexdigest())
            finally:
                shutil.rmtree(tmp, ignore_errors=True)
        self.assertEqual(digests[0], digests[1])
        with open(os.path.join(HERE, "entry.png"), "rb") as fh:
            self.assertEqual(digests[0],
                             hashlib.sha256(fh.read()).hexdigest())

    def test_stdlib_only(self):
        with open(os.path.join(HERE, "main.py")) as fh:
            src = fh.read()
        for line in src.splitlines():
            s = line.strip()
            if s.startswith("import ") or s.startswith("from "):
                mod = s.split()[1].split(".")[0]
                self.assertIn(mod, sys.stdlib_module_names,
                              "non-stdlib import: %s" % s)


if __name__ == "__main__":
    unittest.main(verbosity=2)
