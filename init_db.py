import sqlite3
import json
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'agrispark.db')
JSON_PATH = os.path.join(os.path.dirname(__file__), 'data', 'advisories.json')

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Create tables
    tables = {
        'weather_advisories': 'weather',
        'crop_management': 'crop_management',
        'schemes': 'schemes'
    }

    for table_name in tables.keys():
        cursor.execute(f'''
            CREATE TABLE IF NOT EXISTS {table_name} (
                id TEXT PRIMARY KEY,
                query TEXT,
                answer TEXT
            )
        ''')
        cursor.execute(f'DELETE FROM {table_name}') # Clear existing data if any

    # Load data
    with open(JSON_PATH, 'r') as f:
        data = json.load(f)

    for table_name, json_key in tables.items():
        if json_key in data:
            records = data[json_key]
            for record in records:
                cursor.execute(f'''
                    INSERT INTO {table_name} (id, query, answer)
                    VALUES (?, ?, ?)
                ''', (record['id'], record['query'], record['answer']))

    conn.commit()
    conn.close()
    print("Database initialized successfully.")

if __name__ == '__main__':
    init_db()
