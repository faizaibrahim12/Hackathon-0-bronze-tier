@echo off
echo Installing LinkedIn Poster dependencies...

pip install -r requirements.txt

echo.
echo LinkedIn Poster dependencies installed.
echo.
echo To test the LinkedIn Poster, run:
echo python test_linkedin_poster.py
echo.
echo To run as a continuous service, run:
echo python linkedin_poster_service.py
echo.
echo NOTE: You will need either:
echo   1. LinkedIn API access token (with w_member_social permission), OR
echo   2. LinkedIn username/password for web automation (alternative method)
echo.
echo For web automation, you'll also need ChromeDriver:
echo   Download from: https://chromedriver.chromium.org/
echo   Place in PATH or in the same directory as the script
echo.

pause