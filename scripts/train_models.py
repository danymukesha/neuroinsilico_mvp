#!/usr/bin/env python3
import sys
import pandas as pd
from sklearn.model_selection import RepeatedStratifiedKFold, cross_val_score
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
import numpy as np

def main(input_csv, out_csv):
    df = pd.read_csv(input_csv, index_col=0)
    y = df['diagnosis'].map({'AD':1,'HC':0}).values
    X = df.drop(columns=['diagnosis','age','sex'], errors='ignore').values
    cv = RepeatedStratifiedKFold(n_splits=5, n_repeats=2, random_state=42)
    models = {
        'logistic_l1': LogisticRegression(penalty='l1', solver='liblinear', max_iter=1000),
        'rf': RandomForestClassifier(n_estimators=200, random_state=42)
    }
    rows = []
    for name, model in models.items():
        scores = cross_val_score(model, X, y, cv=cv, scoring='roc_auc', n_jobs=1)
        rows.append({'model': name, 'mean_auc': np.mean(scores), 'std_auc': np.std(scores)})
    pd.DataFrame(rows).to_csv(out_csv, index=False)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
