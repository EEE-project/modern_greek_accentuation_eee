"""The >>> examples of docs.rst run as tests."""
import doctest
from pathlib import Path


def load_tests(loader, tests, ignore):
    docs = Path(__file__).resolve().parents[2] / 'docs.rst'
    tests.addTests(doctest.DocFileSuite(str(docs), module_relative=False, encoding='utf-8'))
    return tests
