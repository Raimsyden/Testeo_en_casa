import unittest

class TestExample(unittest.TestCase):
    def test_addition(self):
        self.assertEqual(2 + 2, 4)
    
    def test_string(self):
        self.assertTrue("hello".startswith("h"))

if __name__ == "__main__":
    unittest.main()