# Compares schema dicts and outputs migration SQL
OLD_SCHEMA = {
    'users': {'id': 'INT', 'name': 'VARCHAR(100)', 'email': 'VARCHAR(200)'}
}
NEW_SCHEMA = {
    'users': {'id': 'INT', 'name': 'VARCHAR(200)', 'email': 'VARCHAR(200)', 'created_at': 'TIMESTAMP'}
}

for table, new_cols in NEW_SCHEMA.items():
    old_cols = OLD_SCHEMA.get(table, {})
    for col, dtype in new_cols.items():
        if col not in old_cols:
            print(f"ALTER TABLE {table} ADD COLUMN {col} {dtype};")
        elif old_cols[col] != dtype:
            print(f"ALTER TABLE {table} MODIFY COLUMN {col} {dtype};")
