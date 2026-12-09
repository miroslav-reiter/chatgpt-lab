import unittest
from report import status_label


class TestStatus(unittest.TestCase):
    def test_paid(self):
        self.assertEqual(status_label('uhradená'), 'uhradená')

    def test_unpaid(self):
        self.assertEqual(status_label('neuhradená'), 'neuhradená')


if __name__ == '__main__':
    unittest.main()
