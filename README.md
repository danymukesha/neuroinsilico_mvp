# NeuroInSilico MVP

Lightweight, reproducible repository skeleton for the NeuroInSilico MVP: cloud-deployable multi-omics analytics for early Alzheimer's risk detection.

## Contents
- `data/` - example data directories
- `notebooks/` - proof-of-concept notebook (uses synthetic data by default)
- `scripts/` - preprocessing, integration, training and explainability stubs
- `Snakefile` - Snakemake pipeline skeleton
- `environment.yml` - conda environment

## Quickstart (local)
1. Create environment:
```bash
conda env create -f environment.yml
conda activate neuroinsilico-mvp
```
2. Run Snakemake (demo will run with synthetic data):
```bash
snakemake --cores 2
```
3. Open the notebook:
```bash
jupyter lab notebooks/poc_metabolomics.ipynb
```

## Notes about real public datasets
This repo uses synthetic data for the demo pipeline. To run with real public metabolomics datasets (examples: MetaboLights studies), download the CSV-formatted sample-by-feature matrix into `data/raw/metabolomics.csv` and a `metadata.csv` with columns: `sample_id, diagnosis, age, sex`.

See `notebooks/poc_metabolomics.ipynb` for example code to load MetaboLights/AD public datasets.
