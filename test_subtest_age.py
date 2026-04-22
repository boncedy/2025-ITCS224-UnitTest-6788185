import unittest

def is_child(age):
    if 0 <= age <= 9:
        print(f"{age} is considered as a child.")
        return True
    return False

def is_adult(age):
    if 20 <= age <= 59:
        print(f"{age} is considered as an adult.")
        return True
    return False

def is_golden(age):
    if age >= 60:
        print(f"{age} is considered as a golden age.")
        return True
    return False


class TestIsChild(unittest.TestCase):

    def test_child_age(self):
        for age in range(0, 10):
            with self.subTest(age=age):
                self.assertEqual(is_child(age), True)

    def test_adult_age(self):
        for age in range(20, 60):
            with self.subTest(age=age):
                self.assertEqual(is_adult(age), True)

    def test_golden_age(self):
        for age in range(60, 101):
            with self.subTest(age=age):
                self.assertEqual(is_golden(age), True)


if __name__ == "__main__":
    unittest.main(verbosity=2)