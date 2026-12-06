# FEDSHIELD — Federated AI Security Lab
Offline experimental study of model-update robustness in federated network intrusion detection.

## Run locally
Use the official UNSW-NB15 training/testing CSV files in `data/`. Install `python -m pip install -r requirements.txt`, run `python train.py`, then `python -m streamlit run app.py`. Default: 3 seeds, 12 rounds, 27 scenarios per seed. Runtime depends on hardware. For a quick pipeline check use `python train.py --rounds 2 --seeds 42 --limit 3000 --output smoke_results` (not publishable benchmark results).

## Methodology
Five simulated clients train logistic SGD classifiers. Compare centralized SGD, IID FedAvg and label-skewed clients. Non-IID experiments compare weighted FedAvg, unweighted mean, coordinate median, trimmed mean and norm-clipped mean under clean, sign-flip and Gaussian update perturbations with one or two malicious clients. Client selection and local ordering are paired across defenses. Report macro F1, recall, precision, ROC-AUC, false-positive rate, category-specific recall and estimated model-vector communication. Repeat across three seeds and report descriptive sample standard deviation. No test-driven hyperparameter selection.

## Limitations
Single process, centralized training-only preprocessing, no formal privacy guarantee, secure aggregation or differential privacy. Fixed test split, no external validation. Synthetic perturbations are not comprehensive adversarial evaluation. Median and other defenses are not guaranteed to succeed. Communication is estimated, not measured. AI-assisted implementation; understand and verify before presenting. Results must be generated locally; no fabricated benchmark values.

## Deployment
Upload app.py, train.py, requirements.txt, README.md and generated results/ to a public repository. Keep data/ out of Git. Deploy app.py on Streamlit Community Cloud. Add the actual live URL after deployment.

Dataset: Moustafa and Slay, UNSW-NB15 (2015), https://research.unsw.edu.au/projects/unsw-nb15-dataset
