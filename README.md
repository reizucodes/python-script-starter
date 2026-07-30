# Python Script Starter

Small, practical starter for BI/reporting scripts that need to load DB creds, read SQL files, and verify a basic MySQL connection.

## What this starter includes

- credential loading from `creds/db_creds.json`
- `creds/db_creds.example.json` as a template to copy from
- SQL loading from `sql/`
- a simple starter query in `sql/test_connection.sql`
- a basic MySQL connection check in `main.py`
- optional SSH-tunnel support, enabled per-country via the `use_ssh_tunnel` flag

The current bootstrap does not add its own error handling: if `creds/db_creds.json` is missing, a required field is absent, or the database is unreachable, the underlying exception propagates directly.

## Folder structure

```text
python-script-starter/
├── creds/
├── logs/
├── output/
├── sql/
├── main.py
├── requirements.txt
└── README.md
```

- `creds/` - database credential files
- `sql/` - SQL files loaded by the script
- `logs/` - optional place for script logs
- `output/` - optional place for exported reports/files
- `main.py` - starter entry point

## Current behavior

`main.py` currently:

1. loads DB creds for country code `PH`
2. reads `sql/test_connection.sql`
3. opens an SSH tunnel first when the creds have `use_ssh_tunnel: true`
4. opens a MySQL connection, runs the query, and returns the rows
5. closes the connection (and tunnel, if opened) in a `finally` block

Credential fields are read directly from the creds file; the starter does not pre-validate them, so a missing field surfaces as a `KeyError` when it is used.

## Requirements

The starter targets Python 3.9 or newer. 3.9 is the floor for two reasons:

- The code uses modern type-hint syntax (`dict[...]`, `X | None`) kept 3.9-compatible via `from __future__ import annotations`.
- `mysql-connector-python` 9.x requires Python 3.9+.

Any Python 3.9+ interpreter works. Optionally, you can use pyenv to manage or pin the version:

```bash
pyenv install 3.9
pyenv local 3.9
```

`pyenv local` writes a `.python-version` file that pins the version for this project folder (it travels with the repo). Alternatively, `pyenv shell 3.9` sets the version for only the current terminal session, which is useful for a quick one-off but is not persisted.

## Setup

1. Create `creds/db_creds.json` from `creds/db_creds.example.json`.
2. Replace the example values with your real database credentials.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the starter:

   ```bash
   python main.py
   ```

## SQL usage

- Put your query files in `sql/`.
- The current bootstrap reads `sql/test_connection.sql`.
- Replace that file or update `main.py` to load a different SQL file for your project.
- If the SQL file is missing, the script now fails with a clear file path.

## Start a new project from this starter

1. Copy this folder into your new project location.
2. Rename the copied folder.
3. Set up `creds/db_creds.json`.
4. Add or replace SQL files in `sql/`.
5. Update `main.py` for your actual query flow, transforms, exports, and logging.
6. Install dependencies and run the script to confirm the bootstrap still works.

Example:

```bash
cp -R python-script-starter my-new-python-project
cd my-new-python-project
pip install -r requirements.txt
python main.py
```

## Credentials notes

- `creds/db_creds.json` is the file the script loads; there is no automatic fallback, so it must exist.
- Copy `creds/db_creds.example.json` to `creds/db_creds.json` to get started.
- The example file is useful as a template, but it should not contain real credentials.
- `host`, `user`, `password`, and `database` are the minimum required fields for the current bootstrap.

## Optional SSH note

`db.py` imports `sshtunnel` at module load and opens a tunnel when a country's creds set `use_ssh_tunnel: true`, so `sshtunnel` and `paramiko` are required for the script to import and run. If you never use tunnels you can remove the import and those dependencies.

## Dependency note

The starter uses `mysql-connector-python` and `sshtunnel` (which pulls in `paramiko`). Add other packages later when your actual script needs them.
