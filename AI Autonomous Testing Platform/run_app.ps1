Set-Location -Path $PSScriptRoot

if (-not (Test-Path ".\.venv\Scripts\python.exe")) {
    Write-Host "Creating virtual environment..."
    python -m venv .venv
}

Write-Host "Installing dependencies..."
.\.venv\Scripts\python.exe -m pip install -r requirements.txt

Write-Host "Starting Autonomous Agent Driven QE Framework at http://localhost:8501"
.\.venv\Scripts\python.exe -m streamlit run frontend/app.py --server.port=8501
