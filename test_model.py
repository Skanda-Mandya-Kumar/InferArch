import unittest
from model import *

class ModelTest(unittest.TestCase):
    def test_reference(self):
        self.assertEqual(roofline(100,200,100,100)["seconds"],2)

if __name__ == "__main__": unittest.main()
