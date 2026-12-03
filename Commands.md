# Important Commands

## 1. Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment (Windows)
venv\Scripts\activate

# Activate virtual environment (Linux / macOS)
source venv/bin/activate

# Deactivate virtual environment
deactivate
```

## 2. Package Management

```bash
# Install a package
pip install package_name

# Install FastAPI and Uvicorn
pip install fastapi uvicorn

# Install all dependencies
pip install -r requirements.txt

# Generate requirements.txt
pip freeze > requirements.txt

# Check installed packages
pip list

# Show package details
pip show fastapi

# Uninstall a package
pip uninstall package_name
```

## 3. Run Python Application

```bash
# Run Python file
python main.py

# Run with command-line arguments
python main.py --service vehicle

# Run filter service
python main.py --service filter
```

## 4. FastAPI Commands

```bash
# Start FastAPI development server
uvicorn main:app --reload

# Run using a specific host and port
uvicorn main:app --host 127.0.0.1 --port 8000 --reload

# Run on all network interfaces
uvicorn main:app --host 0.0.0.0 --port 8000 --reload

# Run with multiple workers (production deployment)
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

## 5. FastAPI URLs

```text
# Base URL
http://127.0.0.1:8000

# Swagger UI (Interactive API Documentation)
http://127.0.0.1:8000/docs

# ReDoc (API Documentation)
http://127.0.0.1:8000/redoc

# OpenAPI JSON Schema
http://127.0.0.1:8000/openapi.json
```

## 6. Testing Commands

```bash
# Install pytest
pip install pytest

# Run all tests
pytest

# Run tests with verbose output
pytest -v

# Run a specific test file
pytest tests/test_vehicles.py

# Run with detailed output
pytest -vv

# Stop after first failure
pytest -x
```

## 7. Git Commands

```bash
# Initialize Git repository
git init

# Check repository status
git status

# Add all files
git add .

# Commit changes
git commit -m "Initial commit"

# Push to GitHub
git push origin main

# Pull latest changes
git pull origin main

# Create a new branch
git checkout -b feature/fastapi-integration

# Switch branch
git checkout main

# View commit history
git log --oneline
```

## 8. Useful Python Commands

```bash
# Check Python version
python --version

# Check pip version
pip --version

# Execute Python module
python -m module_name

# Check installed Python modules
python -m pip list

# Upgrade pip
python -m pip install --upgrade pip

# Compile Python file
python -m py_compile main.py
```

## 9. Troubleshooting Commands

```bash
# Check which Python executable is being used
where python

# Check which pip executable is being used
where pip

# Check Uvicorn installation
pip show uvicorn

# Check FastAPI installation
pip show fastapi

# Reinstall dependencies
pip install --force-reinstall -r requirements.txt

# Clear pip cache
pip cache purge
```

## 10. Quick Reference

| Task | Command |
|---|---|
| Create environment | `python -m venv venv` |
| Activate environment | `venv\Scripts\activate` |
| Install dependencies | `pip install -r requirements.txt` |
| Save dependencies | `pip freeze > requirements.txt` |
| Run Python app | `python main.py` |
| Run FastAPI | `uvicorn main:app --reload` |
| Run tests | `pytest -v` |
| Check Git status | `git status` |
| Commit changes | `git commit -m "message"` |
| Push to GitHub | `git push origin main` |

---

**Note:**
- Activate your virtual environment before installing packages or running the application.
- Run Uvicorn from the directory containing `main.py`.
- Use `--reload` during development only.
- Do not commit your `venv/`, `.env`, or sensitive API keys to GitHub.
- Keep `requirements.txt` updated whenever dependencies change.