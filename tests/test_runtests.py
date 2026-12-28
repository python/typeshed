from __future__ import annotations

import io
import runpy
import subprocess
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch


class RunTestsTest(unittest.TestCase):
    def test_pyright_regression_diagnostics(self) -> None:
        def run(command: list[str | Path], **_kwargs: object) -> subprocess.CompletedProcess[str]:
            if "tests/pyright_test.py" in command:
                if "pyrightconfig.testcases.json" in map(str, command):
                    return subprocess.CompletedProcess(command, 1, stderr="regression diagnostic")
                return subprocess.CompletedProcess(command, 0, stderr="stub diagnostic")
            return subprocess.CompletedProcess(command, 0, stderr="")

        argv = ["tests/runtests.py", "stdlib/abc.pyi", "--python-version", "3.12"]
        output = io.StringIO()
        with patch.object(sys, "argv", argv), patch.object(subprocess, "run", run), redirect_stdout(output):
            with self.assertRaises(SystemExit) as exit_info:
                runpy.run_path(argv[0], run_name="__main__")

        self.assertEqual(exit_info.exception.code, 1)
        diagnostics = [line for line in output.getvalue().splitlines() if line.endswith(" diagnostic")]
        self.assertEqual(diagnostics, ["stub diagnostic", "regression diagnostic"])
