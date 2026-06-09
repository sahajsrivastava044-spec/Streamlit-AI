# Streamlit AI Assistant

A simple Streamlit app that uses the Google GenAI Python SDK to generate AI responses based on user questions.

## Project Structure

- `app.py` — the main Streamlit application.
- `venv/` — local Python virtual environment (ignored by `.gitignore`).
- `.gitignore` — ignores the `venv` folder.
- `requirements.txt` — Python dependencies for the project.

## What this project does

This app asks the user for a question, sends the question to the Google GenAI `gemini-2.5-flash` model, and displays the response in Streamlit.

> Important: The current version of `app.py` uses the `google-genai` package and requires a valid Google GenAI API key.

## Getting Started

### 1. Clone the repository

```bash
git clone <repo-url>
cd streamlit-project
```

### 2. Create a virtual environment

#### Windows PowerShell

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

#### Windows Command Prompt

```cmd
python -m venv venv
venv\Scripts\activate
```

#### macOS / Linux / Bash

```bash
python3 -m venv venv
source venv/bin/activate
```

#### Git Bash on Windows

```bash
python -m venv venv
source venv/Scripts/activate
```

### 3. Install dependencies

After activating the virtual environment, install the required packages.

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

If you prefer not to use `requirements.txt`, you can install directly:

```bash
pip install streamlit google-genai
```

### 4. Set your API key

This project needs a Google GenAI API key to work. Store it in an environment variable instead of hardcoding it.

#### Windows PowerShell

```powershell
$env:GENAI_API_KEY = "your_api_key_here"
```

#### Windows Command Prompt

```cmd
set GENAI_API_KEY=your_api_key_here
```

#### macOS / Linux / Bash

```bash
export GENAI_API_KEY="your_api_key_here"
```

### 5. Run the app

```bash
streamlit run app.py
```

Then open the local URL printed by Streamlit in your browser.

## Recommended best practices

- Do not commit the `venv/` directory. It is already ignored by `.gitignore`.
- Keep your API keys secret. Use environment variables or a `.env` file and do not commit them.
- Use `requirements.txt` so other developers can install exactly the needed packages.
- Use Python 3.11 or later for compatibility with recent packages.
- If the model responds with a `503` or high-demand error, try again later or switch to a different model.

## Troubleshooting

- If activation fails in PowerShell, run:
  ```powershell
  Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass -Force
  .\venv\Scripts\Activate.ps1
  ```
- If `streamlit` is not found after activating, ensure the virtual environment is active and reinstall dependencies.
- If the model returns `503 UNAVAILABLE`, the API endpoint is under load. Wait a few minutes and retry.

## Notes

- This README is written to support Windows PowerShell, Windows Command Prompt, macOS, Linux, and Bash users.
- If you want, you can improve the app by loading the API key from `os.environ` and adding retry/backoff logic for model calls.
