# Backend (FastAPI)

## Setup with virtual environment

1. **Copy environment file:**
   ```powershell
   copy .env.example .env
   ```
   Edit `.env` if needed. By default, CORS allows `http://localhost:3000` only.

2. **Create a virtual environment:**
   ```powershell
   python -m venv venv
   ```

3. **Activate the virtual environment:**
   - Windows (PowerShell):
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   - Windows (CMD):
     ```cmd
     venv\Scripts\activate.bat
     ```

4. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

5. **Run the server:**
   ```powershell
   uvicorn main:app --reload
   ```

   Or use Python module syntax (works even if uvicorn isn't in PATH):
   ```powershell
   python -m uvicorn main:app --reload
   ```

The API will be available at **http://localhost:8000**.

## Netlify deployment

This repo can be deployed as its own Netlify site using `netlify.toml` and Python Netlify Functions.

Endpoints after deploy:

- `GET /` returns the health response
- `POST /pipelines/parse` parses the submitted pipeline

Set this environment variable in Netlify before deploying:

- `CORS_ORIGINS=https://your-frontend-site.netlify.app`

If you want to allow multiple origins, separate them with commas.
