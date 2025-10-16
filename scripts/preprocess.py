#!/usr/bin/env python3
import sys
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler

def main(input_csv, output_csv):
    df = pd.read_csv(input_csv, index_col=0)
    # simple imputation and scaling
    imputer = SimpleImputer(strategy='median')
    X = imputer.fit_transform(df.values)
    scaler = StandardScaler()
    Xs = scaler.fit_transform(X)
    df_proc = pd.DataFrame(Xs, index=df.index, columns=df.columns)
    df_proc.to_csv(output_csv)

if __name__ == '__main__':
    if len(sys.argv) < 3:
        print('Usage: preprocess.py input.csv output.csv')
    else:
        main(sys.argv[1], sys.argv[2])
