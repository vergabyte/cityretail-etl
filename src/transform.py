import pandas as pd
from .config import PROCESSED_DATA_PATH, logger

def standardize_cities(stores, lookup):
    merged = stores.merge(lookup, left_on='city', right_on='rawcity', how='left')
    merged = merged.drop(columns=['city', 'rawcity']).rename(columns={'standardcity': 'city'})
    
    if merged['city'].isnull().any():
        logger.warning('Some cities could not be standardized')
    
    return merged

def enrich_calendar(calendar):
    calendar['date'] = pd.to_datetime(calendar['date'], errors='coerce')
    
    if calendar['date'].isnull().any():
        logger.warning('Some dates could not be parsed')
    
    calendar['weeknumber'] = calendar['date'].dt.isocalendar().week
    calendar['isweekend'] = calendar['date'].dt.weekday >= 5
    
    return calendar

def save_processed_data(data):
    for name, df in data.items():
        path = PROCESSED_DATA_PATH / f'{name}.csv'
        df.to_csv(path, index=False)
        logger.info(f'Saved {name}')