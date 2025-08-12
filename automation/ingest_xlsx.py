# Minimal ingestion demo (doesn't require actual DB)
import pandas as pd
import sys
def ingest(path):
    df = pd.read_excel(path)
    print('Ingest rows:', len(df))
if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: python ingest_xlsx.py file.xlsx')
    else:
        ingest(sys.argv[1])
