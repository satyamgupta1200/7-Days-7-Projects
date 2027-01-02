# SQLite Schema Diff Tool

This project is a CLI tool to compare two SQLite database schemas and report added, removed, and changed columns/indexes.

## Setup

1. Clone the repository:
   ```sh
   git clone https://github.com/yourusername/sqlite-schema-diff-tool.git
   cd sqlite-schema-diff-tool
   ```

2. Install dependencies:
   ```sh
   pip install -r requirements.txt
   ```

## Running the Tool

1. Create two SQLite databases with sample data. For example, create `db1.sqlite` and `db2.sqlite` with the following content:

   ```sql
   -- db1.sqlite
   CREATE TABLE example_table (
       id INTEGER PRIMARY KEY,
       name TEXT NOT NULL
   );

   -- db2.sqlite
   CREATE TABLE example_table (
       id INTEGER PRIMARY KEY,
       name TEXT NOT NULL,
       age INTEGER
   );
   ```

2. Run the tool:
   ```sh
   python main.py db1.sqlite db2.sqlite
   ```

## Testing

To run the tests, use:
