@echo off
set "VENV_DIR=.venv"

if not exist "%VENV_DIR%" (
    echo Creating virtual environment...
    python -m venv "%VENV_DIR%"
    if %errorlevel% neq 0 (
        echo Failed to create virtual environment.
        pause
        exit /b %errorlevel%
    )
    
    echo Activating virtual environment...
    call "%VENV_DIR%\Scripts\activate.bat"
    
    echo Installing dependencies...
    pip install -r requirements.txt
    if %errorlevel% neq 0 (
        echo Failed to install dependencies.
        pause
        exit /b %errorlevel%
    )
) else (
    echo Activating virtual environment...
    call "%VENV_DIR%\Scripts\activate.bat"
)

echo Starting Symlink Creator...
python symlink_creator_gui.py
if %errorlevel% neq 0 (
    echo Application exited with error.
    pause
)
