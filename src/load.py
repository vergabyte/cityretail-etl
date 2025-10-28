import os
import psycopg2
import pandas as pd
import time
from .config import PROCESSED_DATA_PATH, logger

def wait_for_db(config, retries=5):
    for _ in range(retries):
        conn = psycopg2.connect(**config)
        conn.close()
        logger.info('Database ready')
        return

def load_table(cursor, filepath, table):
    df = pd.read_csv(filepath).astype(object)
    cursor.execute(f'DELETE FROM {table}')
    
    cols = ', '.join(df.columns)
    vals = ', '.join(['%s'] * len(df.columns))
    cursor.executemany(f'INSERT INTO {table} ({cols}) VALUES ({vals})', df.values.tolist())
    
    logger.info(f'{table}: {len(df)} rows')

def exec_sql(cursor, filename):
    with open(f'sql/{filename}', 'r') as f:
        cursor.execute(f.read())
    logger.info(f'Executed {filename}')

def load_to_database():
    logger.info('Loading to database')
    
    config = {
        'host': os.environ['DB_HOST'],
        'port': os.environ['DB_PORT'],
        'dbname': os.environ['DB_NAME'],
        'user': os.environ['DB_USER'],
        'password': os.environ['DB_PASS']
    }
    
    wait_for_db(config)
    
    tables = [
        ('products', 'DimProduct'),
        ('stores', 'DimStore'),
        ('calendar', 'DimDate'),
        ('sales', 'FactSales')
    ]
    
    start = time.time()
    
    conn = psycopg2.connect(**config)
    with conn:
        with conn.cursor() as cur:
            cur.execute('DELETE FROM factsales')
            
            for file, table in tables:
                load_table(cur, PROCESSED_DATA_PATH / f'{file}.csv', table)
            
            exec_sql(cur, 'kpi_views.sql')
            exec_sql(cur, 'kpi_indexes.sql')
    
    logger.info(f'Load complete: {time.time() - start:.2f}s')

if __name__ == '__main__':
    load_to_database()