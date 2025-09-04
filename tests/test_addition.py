from pages.calculator_page import CalculatorPage


def test_addition_2_plus_3_equals_5(appium_driver):
    calc = CalculatorPage(appium_driver)
    calc.tap_digit(2)
    calc.tap_plus()
    calc.tap_digit(3)
    calc.tap_equals()
    assert "5" in calc.result_text()