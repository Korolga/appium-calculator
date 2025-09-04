Minimal Appium + Pytest project to automate a stock Android Calculator on a real device or emulator.
- **Node.js** (LTS)
- **Appium v2**
```bash
npm i -g appium
appium -v
appium driver install uiautomator2
```
- **Android SDK + adb** (Android Studio → SDK Manager). Verify:
```bash
adb version
adb devices
```
- A device/emulator with a Calculator app installed.


## 1) Create project & install deps
```bash
mkdir -p ~/AndroidStudioProjects/appium-calculator && cd $_
# create files as in this repo structure
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```


## 2) Fill .env
```bash
cp .env.example .env
# edit .env
```
Find your calculator package & main activity:
```bash
# list packages that look like calculator
adb shell pm list packages | grep -i calcul


# resolve the LAUNCHER activity for the package (replace PACKAGE below)
adb shell cmd package resolve-activity \
-a android.intent.action.MAIN \
-c android.intent.category.LAUNCHER \
PACKAGE
# Look for 'name=' in output; that's your APP_ACTIVITY
```
Examples:
- Samsung: `APP_PACKAGE=com.sec.android.app.popupcalculator`, `APP_ACTIVITY=com.sec.android.app.popupcalculator.Calculator`
- Google: `APP_PACKAGE=com.google.android.calculator`, `APP_ACTIVITY=com.android.calculator2.Calculator` (verify on your device)


Optionally set `ANDROID_UDID` from `adb devices` if you have multiple devices.


## 3) Start Appium server
```bash
appium
# keep it running in this terminal
```


## 4) Run tests
```bash
# in project root, with venv active
pytest -q
# or run a single test
pytest -q tests/test_addition.py
```


## Troubleshooting
- **NoSuchElement**: buttons may differ by OEM. The project tries multiple strategies (text variants). Adjust selectors in `pages/calculator_page.py` if needed.
- **Cannot start app**: confirm APP_PACKAGE/APP_ACTIVITY in `.env`.
- **No device**: start an emulator or connect a phone (USB debugging on).


## Reports / Screenshots
On failure, screenshots are saved to `./screenshots/` (auto-created).