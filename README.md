# Viajes Aventura

## Setup

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
py -m src.main
```

SQLite is the default database. To use MySQL, create the `viajes_aventura` database, set `DB_ENGINE=mysql` and fill in the connection settings in `.env`.

## Test

Create three destinations, list them, update one and deactivate another. Restart the program and check that the changes remain saved. Repeat with MySQL.
