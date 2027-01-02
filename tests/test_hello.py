import unittest

from app.hello import greet


class Greet(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet("Ada"), "Hello, Ada")

    def test_greet_empty_name(self):
        self.assertEqual(greet(""), "Hello, stranger")
