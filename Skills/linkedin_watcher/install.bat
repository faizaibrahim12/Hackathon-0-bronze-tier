@echo off
echo Installing LinkedIn Watcher dependencies...

pip install -r requirements.txt

echo.
echo LinkedIn Watcher dependencies installed.
echo.
echo To test the LinkedIn Watcher, run:
echo python test_linkedin_watcher.py
echo.
echo To run as a continuous service, run:
echo python linkedin_watcher_service.py
echo.
echo NOTE: You will need either:
echo   1. LinkedIn API access token (preferred but limited), OR
echo   2. LinkedIn username/password for web scraping (alternative method)
echo.
echo For web scraping, you'll also need ChromeDriver:
echo   Download from: https://chromedriver.chromium.org/
echo   Place in PATH or in the same directory as the script
echo.

pause