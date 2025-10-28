import os
from pathlib import Path
from loguru import logger

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = Path(os.getenv('DATA_PATH', PROJECT_ROOT / 'data'))
RAW_DATA_PATH = DATA_PATH / 'raw'
PROCESSED_DATA_PATH = DATA_PATH / 'processed'
LOGS_PATH = DATA_PATH / 'logs'

for path in [RAW_DATA_PATH, PROCESSED_DATA_PATH, LOGS_PATH]:
    path.mkdir(parents=True, exist_ok=True)

logger.add(LOGS_PATH / 'etl.log', rotation='10 MB', retention='7 days', level='INFO')