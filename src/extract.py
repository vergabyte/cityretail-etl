import pandas as pd
from .config import RAW_DATA_PATH, logger

def extract_raw_data():
    files = ['calendar', 'cities_lookup', 'products', 'sales', 'stores']
    data = {}
    
    for name in files:
        df = pd.read_csv(RAW_DATA_PATH / f'{name}.csv')
        df.columns = df.columns.str.lower()
        data[name] = df
        logger.info(f'Loaded {name}: {len(df)} rows')
    
    return data