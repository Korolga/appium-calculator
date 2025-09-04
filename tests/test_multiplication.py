from pages.calculator_page import CalculatorPage


def test_multiplication_7_times_8_equals_56(appium_driver):
    calc = CalculatorPage(appium_driver)
    calc.tap_digit(7)
    calc.tap_multiply()
    calc.tap_digit(8)
    calc.tap_equals()
    assert "56" in calc.result_text()