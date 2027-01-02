import sqlite3
import pytest
from main import get_table_schema, compare_schemas

def test_get_table_schema():
    conn = sqlite3.connect(':memory:')
    conn.execute('CREATE TABLE example_table (id INTEGER PRIMARY KEY, name TEXT NOT NULL)')
    schema = get_table_schema(conn, 'example_table')
    assert schema == {'example_table': ['id', 'name']}
    conn.close()

def test_compare_schemas():
    schema1 = {'example_table': ['id', 'name']}
    schema2 = {'example_table': ['id', 'name', 'age']}
    added, removed, changed = compare_schemas(schema1, schema2)
    assert added == ['age']
    assert removed == []
    assert changed == []

    schema1 = {'example_table': ['id', 'name']}
    schema2 = {'example_table': ['id', 'age']}
    added, removed, changed = compare_schemas(schema1, schema2)
    assert added == ['age']
    assert removed == ['name']
    assert changed == []

    schema1 = {'example_table': ['id', 'name']}
    schema2 = {'example_table': ['id', 'name', 'age']}
    added, removed, changed = compare_schemas(schema2, schema1)
    assert added == []
    assert removed == ['age']
    assert changed == []
