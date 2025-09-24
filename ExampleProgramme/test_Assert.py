'''
pytest -v --html=report1.html -k TestAutomation test_Login_Stream1.py::TestAutomation

pytest -v --html=report1.html -k TestAutomation test_Assert.py::TestAutomation
pytest test_Assert.py

'''

# from selenium import webdriver
# from selenium.webdriver.common.by import By

class TestAutomation:

    def test_Assert1(self):
        x = 10
        assert x == 10  # This will pass because the condition is True
        print("Assertion passed.")

    def test_Assert2(self):
        x = 10
        assert x == 1022  # This will pass because the condition is True
        print("Assertion passed.")

    def test_assert3(self):
            x = 10
            try:
                assert x == 10  # This will pass because the condition is True
                print("Assertion passed.")
            except AssertionError:
                print("Not equal")

    def test_assert4(self):
        x = 10
        try:
            assert x == 101  # This will pass because the condition is True
            print("Assertion passed.")
        except AssertionError:
            print("Not equal")
                

# x = 10
# assert x == 5  # This will fail because the condition is False
# print("Assertion passed.")


# x = 10
# y = 5
# assert x + y == 20, "The sum of x and y is not 20"