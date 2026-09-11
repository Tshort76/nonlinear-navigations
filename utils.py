import logging
import logging.config

# Configure logging
logging.config.fileConfig('logging.conf')
log = logging.getLogger(__name__)

def print_sample_rows(df, skip_n: int = 25, print_n: int = 5):
  for idx in range(0, len(df), skip_n):
      print(df.iloc[idx:idx + print_n])
