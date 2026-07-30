from __future__ import annotations

from pprint import pprint
from db import execute_sql_file

DEFAULT_COUNTRY_CODE = "PH"
DEFAULT_SQL_FILE = "test_connection.sql"

def main() -> None:
    rows = execute_sql_file(
        country_code=DEFAULT_COUNTRY_CODE,
        sql_filename=DEFAULT_SQL_FILE,
    )

    print(f"Returned {len(rows)} row(s).\n")
    pprint(rows)


if __name__ == "__main__":
    main()