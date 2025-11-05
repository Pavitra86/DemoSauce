@echo off
echo ====================================================
echo   SauceDemo PyTest Automation Runner
echo ====================================================
echo.

REM Check for virtual environment
IF EXIST venv (
    echo [INFO] Activating virtual environment...
    call venv\Scripts\activate
) ELSE (
    echo [INFO] No virtual environment found. Running with global Python.
)

echo.
echo [STEP 1] Installing dependencies...
pip install -r requirements.txt
echo.

echo [STEP 2] Running PyTest suite...
pytest -v --html=reports\saucedemo_report.html --self-contained-html

echo.
echo ====================================================
echo   ✅ Test Execution Completed!
echo   📄 Report saved to: reports\saucedemo_report.html
echo ====================================================
pause

@echo off
echo [INFO] Checking for virtual environment...
IF NOT EXIST venv (
    echo [INFO] Creating new virtual environment...
    python -m venv venv
)
call venv\Scripts\activate
