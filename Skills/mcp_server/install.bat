@echo off
echo Setting up MCP Server...

echo No additional dependencies required for MCP Server.
echo This skill uses only built-in Python libraries.

echo.
echo MCP Server setup complete.
echo.
echo To configure and run the MCP Server, follow these steps:
echo.
echo 1. Set your email environment variables:
echo    set EMAIL_ADDRESS=your_email@gmail.com
echo    set EMAIL_PASSWORD=your_app_password
echo    set EMAIL_SMTP_SERVER=smtp.gmail.com ^(optional^)
echo    set EMAIL_SMTP_PORT=587 ^(optional^)
echo    set EMAIL_USE_TLS=true ^(optional^)
echo.
echo 2. To test the MCP Server, run:
echo    python test_mcp_server.py
echo.
echo 3. To run the MCP Server, run:
echo    python mcp_server_service.py
echo.
echo For Gmail users: Use an App Password instead of your regular password.
echo Generate an App Password at: Google Account ^> Security ^> App passwords
echo.
echo The server will be available at http://localhost:^<port^>
echo where ^<port^> is automatically assigned ^(usually 8000 or higher^).
echo.

pause