#!/usr/bin/env python3
import sys
import pandas as pd

def main(metabo_csv, metadata_csv, out_csv):
    meta = pd.read_csv(metadata_csv, index_col=0)
    met = pd.read_csv(metabo_csv, index_col=0)
    # simple join on sample id (index)
    df = met.join(meta, how='inner')
    df.to_csv(out_csv)

if __name__ == '__main__':
    if len(sys.argv) < 4:
        print('Usage: integrate_omics.py metabolomics.csv metadata.csv out.csv')
    else:
        main(sys.argv[1], sys.argv[2], sys.argv[3])
