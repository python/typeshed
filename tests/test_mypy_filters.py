"""Test path selection in mypy_test.py without installing packages or running mypy."""

from __future__ import annotations

import unittest
from pathlib import Path

from mypy_test import DIRECTORIES_TO_TEST, TestConfig, match

from ts_utils.stubs import StubFile


def make_config(paths: list[Path]) -> TestConfig:
    return TestConfig(verbose=0, filter=paths, exclude=[], version="3.13", platform="linux")


class TestMypyFilters(unittest.TestCase):
    def test_default_includes_third_party_distributions(self) -> None:
        # Regression test for https://github.com/python/typeshed/pull/8842
        config = make_config(DIRECTORIES_TO_TEST)
        self.assertTrue(config.should_search(Path("stdlib")))
        self.assertTrue(config.should_search(Path("stubs")))
        self.assertTrue(config.should_search(Path("stubs/example")))

    def test_distribution(self) -> None:
        config = make_config([Path("stubs/example")])
        self.assertTrue(config.should_search(Path("stubs")))
        self.assertTrue(config.should_search(Path("stubs/example")))
        self.assertFalse(config.should_search(Path("stubs/example2")))
        self.assertFalse(config.should_search(Path("stdlib")))

    def test_individual_files(self) -> None:
        config = make_config([Path("stdlib/os/path.pyi"), Path("stubs/example/pkg/a.pyi")])
        self.assertTrue(config.should_search(Path("stdlib")))
        self.assertTrue(config.should_search(Path("stubs/example")))
        self.assertTrue(match(StubFile(Path("stubs/example/pkg/a.pyi")), config))
        self.assertFalse(match(StubFile(Path("stubs/example/pkg/b.pyi")), config))

    def test_exclusions_take_precedence(self) -> None:
        config = make_config([Path("stubs/example"), Path("stdlib/os/path.pyi")])
        config.exclude = [Path("stubs/example/pkg"), Path("stdlib/os/path.pyi")]
        self.assertFalse(match(StubFile(Path("stdlib/os/path.pyi")), config))
        self.assertFalse(match(StubFile(Path("stubs/example/pkg/a.pyi")), config))
        self.assertTrue(match(StubFile(Path("stubs/example/other.pyi")), config))
