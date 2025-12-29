"""Tests for the Todo Console Application.

This package contains unit and integration tests for validating
the functionality of the todo application.

Test modules:
- test_models.py: Tests for Task and TaskRepository classes
- test_cli.py: Tests for CLI functions
- test_integration.py: End-to-end workflow tests
"""

import unittest


def load_tests(loader, standard_tests, pattern):
    """Load all test modules in this package."""
    suite = unittest.TestSuite()
    for name in ["test_models", "test_cli", "test_integration"]:
        try:
            module = __import__(f"tests.{name}", fromlist=[name])
            tests = loader.loadTestsFromModule(module)
            suite.addTests(tests)
        except ImportError:
            # Module may not exist yet
            pass
    return suite
