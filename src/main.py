import sys
from dotenv import load_dotenv

load_dotenv()

from .extract import extract_raw_data
from .transform import standardize_cities, enrich_calendar, save_processed_data
from .load import load_to_database
from .config import PROCESSED_DATA_PATH, logger

# TODO: Consider adding scheduler (see TODO.md for options)
def run_etl(force=False):
    logger.info('Starting ETL')
    
    files = ['calendar', 'products', 'sales', 'stores']
    if not force and all((PROCESSED_DATA_PATH / f'{f}.csv').exists() for f in files):
        logger.info('Using cached processed files')
    else:
        logger.info('Processing raw data')
        raw = extract_raw_data()
        
        processed = {
            'stores': standardize_cities(raw['stores'], raw['cities_lookup']),
            'calendar': enrich_calendar(raw['calendar']),
            'products': raw['products'],
            'sales': raw['sales']
        }
        save_processed_data(processed)
    
    load_to_database()
    logger.info('ETL complete')

if __name__ == '__main__':
    run_etl(force='--force' in sys.argv)