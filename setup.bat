@echo off
REM ------------------------------------------------------------
REM Skinfotech Solution - Setup Script
REM ------------------------------------------------------------

REM Create a virtual environment named 'venv' (if it does not already exist)
if not exist venv (
    python -m venv venv
)

REM Activate the virtual environment
call venv\Scripts\activate

REM Upgrade pip (optional but recommended)
python -m pip install --upgrade pip

REM Install required Python packages
pip install -r requirements.txt

REM Set environment variables for Flask
set FLASK_APP=app.py
set FLASK_ENV=development

REM Start the Flask development server
flask run
