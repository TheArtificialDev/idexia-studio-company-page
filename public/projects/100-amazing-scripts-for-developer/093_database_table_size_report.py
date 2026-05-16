import psycopg2, os

conn = psycopg2.connect(os.environ['DATABASE_URL'])
cur  = conn.cursor()

cur.execute("""
    SELECT
        schemaname,
        tablename,
        pg_size_pretty(pg_total_relation_size(schemaname||'.'||tablename)) AS size,
        pg_total_relation_size(schemaname||'.'||tablename) AS size_bytes,
        (SELECT reltuples FROM pg_class WHERE relname=tablename)::bigint AS rows
    FROM pg_tables
    WHERE schemaname = 'public'
    ORDER BY size_bytes DESC
    LIMIT 20
""")
print(f"{'Table':<35} {'Size':>10} {'Rows':>12}")
print("-" * 60)
for row in cur.fetchall():
    print(f"{row[1]:<35} {row[2]:>10} {int(row[4]):>12,}")
