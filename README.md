# NODIQ

**Connect the dots. Command your direction.**

NODIQ is a Personal Intelligence and Decision Support Platform that turns scattered academic documents, notes, notices, assignments, goals, and deadlines into connected knowledge and meaningful actions.

## Project Architecture

```text
NODIQ/
├── app.py                # Main Streamlit entry point
├── requirements.txt      # Python dependencies
├── .env.example          # Environment variable template
├── .gitignore            # Ignored secrets, cache, and local DB files
├── .streamlit/           # Streamlit theme configuration
├── config/               # Settings and environment variable loader
├── database/             # SQLite connection, schema, and parameterized queries
├── core/                 # Models, AI service, document processing, graph engine
├── modules/              # Individual Streamlit page modules
├── components/           # Reusable UI components, sidebar, and CSS styles
├── assets/               # Logo and visual brand assets
├── data/                 # Auto-created local SQLite DB & uploaded files
└── tests/                # Automated tests
```

## Quick Setup (Local)

1. Navigate into the project folder:
   ```powershell
   cd "NODIQ"
   ```
2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
3. *(Optional for Phase 1)* Create your local environment file:
   ```powershell
   copy .env.example .env
   ```
   Add your `GEMINI_API_KEY` inside `.env` when enabling AI features. The app starts cleanly even without an API key.
4. Run the application:
   ```powershell
   python -m streamlit run app.py
   ```
5. Run foundation tests:
   ```powershell
   python -m unittest discover -s tests -v
   ```
