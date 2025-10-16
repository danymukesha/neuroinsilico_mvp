rule all:
    input:
        "results/model_performance.csv",
        "results/shap_summary.png"

rule preprocess:
    input: "data/raw/metabolomics.csv"
    output: "data/processed/metabolomics_processed.csv"
    shell:
        "python scripts/preprocess.py {input} {output}"

rule integrate:
    input:
        metabolomics="data/processed/metabolomics_processed.csv",
        metadata="data/raw/metadata.csv"
    output: "data/integrated/omics_combined.csv"
    shell:
        "python scripts/integrate_omics.py {input.metabolomics} {input.metadata} {output}"

rule train_models:
    input: "data/integrated/omics_combined.csv"
    output: "results/model_performance.csv"
    shell:
        "python scripts/train_models.py {input} {output}"

rule explain:
    input: "data/integrated/omics_combined.csv"
    output: "results/shap_summary.png"
    shell:
        "python scripts/explain_model.py {input} {output}"
