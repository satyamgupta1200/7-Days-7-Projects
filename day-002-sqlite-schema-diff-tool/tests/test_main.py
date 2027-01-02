import sqlite3
import pytest
from main import get_table_schema, compare_schemas, get_index_schema, compare_indexes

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

def test_get_index_schema():
    conn = sqlite3.connect(':memory:')
    conn.execute('CREATE TABLE example_table (id INTEGER PRIMARY KEY, name TEXT NOT NULL)')
    conn.execute('CREATE INDEX idx_name ON example_table (name)')
    index_schema = get_index_schema(conn, 'example_table')
    assert index_schema == {'example_table': ['idx_name']}
    conn.close()

def test_compare_indexes():
    index_schema1 = {'example_table': ['idx_name']}
    index_schema2 = {'example_table': ['idx_name', 'idx_age']}
    added, removed, changed = compare_indexes(index_schema1, index_schema2)
    assert added == ['idx_age']
    assert removed == []
    assert changed == []

    index_schema1 = {'example_table': ['idx_name']}
    index_schema2 = {'example_table': ['idx_age']}
    added, removed, changed = compare_indexes(index_schema1, index_schema2)
    assert added == ['idx_age']
    assert removed == ['idx_name']
    assert changed == []

    index_schema1 = {'example_table': ['idx_name']}
    index_schema2 = {'example_table': ['idx_name', 'idx_age']}
    added, removed, changed = compare_indexes(index_schema2, index_schema1)
    assert added == []
    assert removed == ['idx_age']
    assert changed == []
