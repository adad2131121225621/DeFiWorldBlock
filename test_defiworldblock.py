# test_defiworldblock.py
"""
Tests for DeFiWorldBlock module.
"""

import unittest
from defiworldblock import DeFiWorldBlock

class TestDeFiWorldBlock(unittest.TestCase):
    """Test cases for DeFiWorldBlock class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = DeFiWorldBlock()
        self.assertIsInstance(instance, DeFiWorldBlock)
        
    def test_run_method(self):
        """Test the run method."""
        instance = DeFiWorldBlock()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
