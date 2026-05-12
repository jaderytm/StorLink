# test_storlink.py
"""
Tests for StorLink module.
"""

import unittest
from storlink import StorLink

class TestStorLink(unittest.TestCase):
    """Test cases for StorLink class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = StorLink()
        self.assertIsInstance(instance, StorLink)
        
    def test_run_method(self):
        """Test the run method."""
        instance = StorLink()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
