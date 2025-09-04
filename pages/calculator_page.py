from __future__ import annotations
from typing import Iterable
from appium.webdriver.webdriver import WebDriver
from appium.webdriver.common.appiumby import AppiumBy

class CalculatorPage:
    def __init__(self, driver: WebDriver):
        self.driver = driver

    # ---------- helpers ----------
    def _tap_by_text_variants(self, texts: Iterable[str]):
        last_err = None
        for t in texts:
            try:
                # Prefer Android UIAutomator by exact text
                self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{t}")').click()
                return
            except Exception as e:
                last_err = e
                # try accessibility id (content-desc)
                try:
                    self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, t).click()
                    return
                except Exception as e2:
                    last_err = e2
                # try ID patterns for Google calculator (best-effort)
                try:
                    self.driver.find_element(AppiumBy.ID, f"com.google.android.calculator:id/{t}").click()
                    return
                except Exception as e3:
                    last_err = e3
        raise last_err if last_err else Exception("Element not found by provided text variants")

    # ---------- actions ----------
    def tap_digit(self, d: int):
        assert 0 <= d <= 9
        # try plain text "2", then common resource ids like digit_2
        self._tap_by_text_variants([str(d), f"digit_{d}"])

    def tap_plus(self):
        # Common variants: +, ＋ (full-width), add, op_add
        self._tap_by_text_variants(["+", "＋", "add", "op_add"])

    def tap_multiply(self):
        # Common variants: ×, x, * , multiply, op_mul
        self._tap_by_text_variants(["×", "x", "*", "multiply", "op_mul"])

    def tap_equals(self):
        self._tap_by_text_variants(["=", "equals", "eq"])

    def result_text(self) -> str:
        # Common result ids/text areas across OEMs
        # Try common IDs from Google calculator first, then fallback by content-desc or class
        candidates = [
            (AppiumBy.ID, "com.google.android.calculator:id/result_final"),
            (AppiumBy.ID, "com.google.android.calculator:id/result"),
            (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceIdMatches(".*id/result.*")'),
            (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().className("android.widget.EditText")'),
            (AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().className("android.widget.TextView").instance(0)'),
        ]
        last_err = None
        for by, sel in candidates:
            try:
                el = self.driver.find_element(by, sel)
                text = el.text
                if text:
                    return text
            except Exception as e:
                last_err = e
                continue
        raise last_err if last_err else Exception("Could not read result text")
