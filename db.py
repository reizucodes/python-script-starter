from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import mysql.connector
from mysql.connector.connection_cext import CMySQLConnection


BASE_DIR = Path(__file__).resolve().parent
CREDS_DIR = BASE_DIR / "creds"
SQL_DIR = BASE_DIR / "sql"


def get_db_creds(country_code: str) -> dict[str, Any]:
    creds_file = CREDS_DIR / "db_creds.json"

    with creds_file.open("r", encoding="utf-8") as file:
        creds_by_country: dict[str, dict[str, Any]] = json.load(file)

    return creds_by_country[country_code.upper()]


def load_sql_file(filename: str) -> str:
    return (SQL_DIR / filename).read_text(encoding="utf-8").strip()


def execute_sql_file(
    country_code: str,
    sql_filename: str,
) -> list[dict[str, Any]]:
    db_creds = get_db_creds(country_code)
    query = load_sql_file(sql_filename)

    tunnel: SSHTunnelForwarder | None = None
    connection: CMySQLConnection | None = None
    cursor = None

    try:
        db_host = db_creds["host"]
        db_port = int(db_creds.get("port", 3306))

        if db_creds.get("use_ssh_tunnel") is True:
            from sshtunnel import SSHTunnelForwarder

            tunnel = SSHTunnelForwarder(
                (
                    db_creds["ssh_server_ip"],
                    int(db_creds.get("ssh_server_port", 22)),
                ),
                ssh_username=db_creds["ssh_username"],
                ssh_pkey=db_creds["ssh_pkey"],
                remote_bind_address=(
                    db_creds["ssh_remote_bind_ip"],
                    int(db_creds["ssh_remote_bind_port"]),
                ),
                local_bind_address=("127.0.0.1", int(db_creds.get("local_bind_port", 3307))),
            )

            tunnel.start()

            db_host = "127.0.0.1"
            db_port = int(tunnel.local_bind_port)

            print("Tunnel active:", tunnel.is_active)
            print("Tunnel local port:", db_port)

        connection = mysql.connector.connect(
            host=db_host,
            port=db_port,
            user=db_creds["user"],
            password=db_creds["password"],
            database=db_creds["database"],
        )

        cursor = connection.cursor(dictionary=True)
        cursor.execute(query)

        rows = cursor.fetchall()

        return rows

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None and connection.is_connected():
            connection.close()

        if tunnel is not None:
            tunnel.close()