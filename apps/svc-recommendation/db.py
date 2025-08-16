import os, psycopg
DSN = f"host={os.getenv(POSTGRES_HOST,db)} port=5432 dbname={os.getenv(POSTGRES_DB,capitalguard)} user={os.getenv(POSTGRES_USER,capg)} password={os.getenv(POSTGRES_PASSWORD,capg_secret)}"
def q(sql:str, params:tuple=()):
    with psycopg.connect(DSN) as conn:
        with conn.cursor() as cur:
            cur.execute(sql, params)
            if cur.description:
                return cur.fetchall()
