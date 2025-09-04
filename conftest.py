import os
import subprocess
import pathlib
import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from dotenv import load_dotenv

def _first_adb_device() -> str | None:
    try:
        out = subprocess.check_output(["adb", "devices"], text=True)
    except Exception:
        return None
    lines = [ln.strip() for ln in out.splitlines()[1:] if "\tdevice" in ln]
    return lines[0].split("\t")[0] if lines else None


@pytest.fixture(scope="session")
def appium_driver():
    load_dotenv()

    app_package = os.getenv("APP_PACKAGE")
    app_activity = os.getenv("APP_ACTIVITY")
    udid = os.getenv("ANDROID_UDID") or _first_adb_device()
    server_url = os.getenv("APPIUM_SERVER_URL", "http://127.0.0.1:4723")

    assert app_package, "APP_PACKAGE is not set (.env)"
    assert app_activity, "APP_ACTIVITY is not set (.env)"
    assert udid, "No Android device found. Connect a device or start an emulator."

    caps = {
        "platformName": "Android",
        "appium:automationName": "UiAutomator2",
        "appium:udid": udid,
        "appium:deviceName": udid,
        "appium:appPackage": app_package,
        "appium:appActivity": app_activity,
        "appium:noReset": True,
        "appium:newCommandTimeout": 180,
        "appium:appWaitActivity": ".*",
    }

    options = UiAutomator2Options().load_capabilities(caps)
    driver = webdriver.Remote(server_url, options=options)
    driver.implicitly_wait(5)
    yield driver
    driver.quit()