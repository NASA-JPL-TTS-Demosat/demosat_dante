"""
Test file for demosat_dante that runs core Dante tests.

This imports and runs the base Dante test suite to ensure
demosat_dante is compatible with the core Dante framework.
"""
import pytest
import sys
from pathlib import Path

def test_run_dante_tests():
    """
    Run the core Dante test suite using pytest programmatically.
    """
    # Get the dante test directory path
    import tts_dante.test
    test_dir = Path(tts_dante.test.__file__).parent
    
    # Run pytest on the dante test directory
    exit_code = pytest.main([str(test_dir), '-v'])
    
    # Assert that all tests passed
    assert exit_code == 0, f"Dante core tests failed with exit code {exit_code}. See Dante unit test outputs for more information."
