"""Starter CLI entry point."""

import argparse
import sqlite3
from typing import List, Dict, Tuple


def get_table_schema(conn: sqlite3.Connection, table_name: str) -> Dict[str, List[str]]:
    cursor = conn.cursor()
    cursor.execute(f"PRAGMA table_info({table_name})")
    columns = cursor.fetchall()
    schema = {table_name: [col[1] for col in columns]}
    return schema


def compare_schemas(schema1: Dict[str, List[str]], schema2: Dict[str, List[str]]) -> Tuple[List[str], List[str], List[str]]:
    added_columns = []
    removed_columns = []
    changed_columns = []

    for table, columns in schema1.items():
        if table not in schema2:
            removed_columns.extend(columns)
        else:
            for col in columns:
                if col not in schema2[table]:
                    removed_columns.append(col)
                elif columns.index(col) != schema2[table].index(col):
                    changed_columns.append(col)

    for table, columns in schema2.items():
        if table not in schema1:
            added_columns.extend(columns)
        else:
            for col in columns:
                if col not in schema1[table]:
                    added_columns.append(col)
                elif columns.index(col) != schema1[table].index(col):
                    changed_columns.append(col)

    return added_columns, removed_columns, changed_columns


def main() -> int:
    parser = argparse.ArgumentParser(description="SQLite Schema Diff Tool")
    parser.add_argument("--ping", action="store_true", help="Quick health check")
    parser.add_argument("db1", help="Path to the first SQLite database")
    parser.add_argument("db2", help="Path to the second SQLite database")
    args = parser.parse_args()

    if args.ping:
        print("ok")
        return 0

    conn1 = sqlite3.connect(args.db1)
    conn2 = sqlite3.connect(args.db2)

    schema1 = get_table_schema(conn1, "example_table")
    schema2 = get_table_schema(conn2, "example_table")

    added_columns, removed_columns, changed_columns = compare_schemas(schema1, schema2)

    print(f"Added Columns: {added_columns}")
    print(f"Removed Columns: {removed_columns}")
    print(f"Changed Columns: {changed_columns}")

    conn1.close()
    conn2.close()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
