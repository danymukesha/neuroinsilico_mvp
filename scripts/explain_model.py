#!/usr/bin/env python3
import sys
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
import shap

def main(input_csv, out_png):
    df = pd.read_csv(input_csv, index_col=0)
    y = df['diagnosis'].map({'AD':1,'HC':0}).values
    X = df.drop(columns=['diagnosis','age','sex'], errors='ignore')
    model = RandomForestClassifier(n_estimators=200, random_state=42)
    model.fit(X, y)
    explainer = shap.TreeExplainer(model)
    shap_vals = explainer.shap_values(X)
    shap.summary_plot(shap_vals, X, show=False)
    plt.tight_layout()
    plt.savefig(out_png)
    print('Saved SHAP summary to', out_png)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
