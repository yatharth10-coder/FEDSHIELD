# 🛡️ FEDSHIELD — Federated AI Security Lab

### Robust Federated Learning for Network Intrusion Detection Under Adversarial Model Updates

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Cybersecurity](https://img.shields.io/badge/Cybersecurity-000000?style=for-the-badge)
![Federated Learning](https://img.shields.io/badge/Federated_Learning-00599C?style=for-the-badge)
![Machine Learning](https://img.shields.io/badge/Machine_Learning-FF6F00?style=for-the-badge)
![Scikit-Learn](https://img.shields.io/badge/Scikit_Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Research](https://img.shields.io/badge/Research-Advanced_Undergraduate-success?style=for-the-badge)

---

## 🌐 Live Interactive Research Dashboard

**Live Application:** https://fedshieldd.streamlit.app

**GitHub Repository:** https://github.com/yatharth10-coder/FEDSHIELD

The publicly accessible dashboard enables researchers, students, and cybersecurity professionals to explore federated learning experiments, adversarial model-update scenarios, defensive aggregation strategies, and network intrusion detection performance without installing additional software.

---

## 📖 Abstract

FEDSHIELD is a cybersecurity research prototype investigating the robustness of federated machine learning systems for network intrusion detection under adversarial conditions.

Traditional centralized machine learning requires organizations to consolidate training data, introducing potential privacy, governance, and security concerns. Federated learning provides an alternative approach in which participating clients collaboratively train a global model by exchanging model updates rather than raw training records.

However, federated learning introduces additional security challenges, particularly when malicious participants manipulate their model updates to degrade global model performance.

FEDSHIELD investigates these challenges through a controlled five-client simulation using the UNSW-NB15 cybersecurity benchmark dataset. The framework evaluates multiple aggregation strategies under heterogeneous data distributions and simulated model-poisoning conditions.

The experimental framework incorporates repeated random-seed evaluation, attack-specific performance analysis, communication-cost estimation, and an interactive research dashboard.

---

## 🎯 Research Objectives

- Investigate federated learning for network intrusion detection.
- Compare centralized and federated machine learning approaches.
- Evaluate the impact of heterogeneous client data distributions.
- Analyze adversarial model-update manipulation.
- Investigate the effectiveness of robust aggregation algorithms.
- Evaluate performance under different malicious-client ratios.
- Analyze detection performance across multiple cyberattack categories.
- Examine the trade-off between attack detection and false-positive rates.
- Improve experimental reproducibility through repeated random-seed evaluation.

---

## 🔬 Primary Research Question

**How do heterogeneous client data distributions and malicious model updates affect federated intrusion detection, and which aggregation strategies recover model performance under adversarial conditions?**

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[UNSW-NB15 Cybersecurity Dataset] --> B[Data Preprocessing]
    B --> C[Client Data Partitioning]
    C --> D1[Client 1]
    C --> D2[Client 2]
    C --> D3[Client 3]
    C --> D4[Client 4]
    C --> D5[Client 5]
    D1 --> E[Local Model Updates]
    D2 --> E
    D3 --> E
    D4 --> E
    D5 --> E
    E --> F[Adversarial Update Simulation]
    F --> G[Aggregation Strategies]
    G --> H[Global Federated Model]
    H --> I[Performance Evaluation]
    H -. Next Training Round .-> C
    I --> J[Experimental Results]
    J --> K[Interactive Streamlit Dashboard]
```

The architecture represents a controlled, single-process federated learning simulation rather than a physically distributed production network.

---

## ⚙️ Core Research Features

| Research Component | Implementation |
|---|---|
| Federated Learning | Five simulated clients |
| Centralized Baseline | Logistic SGD classifier |
| Federated Averaging | Weighted model-update aggregation |
| Data Heterogeneity | IID and Non-IID partitions |
| Adversarial Learning | Simulated malicious model updates |
| Poisoning Scenarios | Sign-flip and Gaussian perturbations |
| Malicious Participants | 20% and 40% of clients |
| Robust Aggregation | Five aggregation strategies |
| Statistical Evaluation | Three random seeds |
| Training Configuration | Twelve rounds per experimental run |
| Attack-Level Analysis | Category-specific binary detection recall |
| Communication Analysis | Estimated model-vector communication |
| Interactive Visualization | Six dedicated research dashboard sections |
| Cloud Deployment | Streamlit Community Cloud |

---

## 📊 Dataset

### UNSW-NB15 Network Intrusion Detection Dataset

The UNSW-NB15 dataset is a cybersecurity benchmark developed by researchers at the Australian Centre for Cyber Security, UNSW Canberra.

It contains normal and malicious network traffic records representing multiple network attack categories.

| Dataset Property | Value |
|---|---:|
| Training records | 175,341 |
| Testing records | 82,332 |
| Total records | 257,673 |
| Simulated clients | 5 |
| Classification task | Binary intrusion detection |
| Target classes | Normal and Attack |

**Official Dataset:** https://research.unsw.edu.au/projects/unsw-nb15-dataset

### Evaluated Attack Categories

- Analysis
- Backdoor
- Denial of Service (DoS)
- Exploits
- Fuzzers
- Generic
- Reconnaissance
- Shellcode
- Worms

The model performs binary classification. Attack-category analysis evaluates detection recall for known categories rather than predicting individual attack types.

---

## 🧠 Machine Learning Methodology

FEDSHIELD uses a logistic classifier trained through Stochastic Gradient Descent (SGD).

The experimental pipeline includes:

1. Loading the official training and testing datasets.
2. Removing identifiers and target-related columns from input features.
3. Handling missing numerical and categorical values.
4. Applying numerical feature standardization.
5. Applying categorical one-hot encoding.
6. Partitioning training records across simulated clients.
7. Performing local model training.
8. Simulating adversarial model-update perturbations.
9. Aggregating client model updates.
10. Evaluating the resulting global model.
11. Repeating experiments across multiple random seeds.
12. Saving experimental results for interactive visualization.

Preprocessing transformations are fitted using training data and subsequently applied to the held-out testing dataset.

---

## 🌍 Federated Learning Configuration

### IID Data Distribution

Independent and Identically Distributed partitioning randomly distributes training records among five clients, providing an approximately homogeneous experimental setting.

### Non-IID Data Distribution

Non-Independent and Identically Distributed partitioning introduces label imbalance across clients.

This configuration represents a more challenging collaborative learning environment in which participating organizations may observe substantially different proportions of normal and malicious network activity.

### Federated Training Process

- The global model is distributed to simulated clients.
- Each client performs local training using its assigned records.
- Clients generate model updates.
- The aggregation mechanism combines the updates.
- The global model is updated for the next training round.

Raw training records are not exchanged between simulated clients during the federated update process. However, preprocessing is centralized, and the framework does not provide formal privacy guarantees.

---

## ⚔️ Adversarial Model-Update Simulation

FEDSHIELD evaluates the resilience of federated learning under controlled malicious-client scenarios.

### Sign-Flip Perturbation

Simulates malicious participants submitting manipulated model updates that oppose the intended learning direction.

### Gaussian Perturbation

Simulates malicious participants introducing randomized perturbations into their model updates.

### Malicious Client Configurations

| Configuration | Malicious Clients | Proportion |
|---|---:|---:|
| Clean baseline | 0 of 5 | 0% |
| Adversarial scenario A | 1 of 5 | 20% |
| Adversarial scenario B | 2 of 5 | 40% |

These scenarios are implemented exclusively as controlled research simulations for defensive machine learning evaluation.

---

## 🛡️ Robust Aggregation Strategies

| Algorithm | Description |
|---|---|
| FedAvg | Weighted averaging based on client dataset sizes |
| Mean | Unweighted arithmetic averaging |
| Coordinate-wise Median | Aggregation using the median of individual model-update coordinates |
| Trimmed Mean | Aggregation after removing extreme coordinate values |
| Clipped Mean | Norm-based clipping followed by averaging |

The unweighted mean provides an additional comparison baseline because weighted FedAvg and unweighted robust aggregation methods differ in their weighting mechanisms.

---

## 🧪 Experimental Design

| Experimental Parameter | Configuration |
|---|---:|
| Scenarios per random seed | 27 |
| Random seeds | 3 |
| Total experimental runs | 81 |
| Rounds per run | 12 |
| Total round-level evaluations | 972 |
| Simulated clients | 5 |
| Aggregation strategies | 5 |
| Adversarial perturbation types | 2 |
| Random seed values | 42, 43, 44 |

The framework uses paired malicious-client selection and local data ordering across aggregation methods to improve comparability.

Results are summarized using the mean and sample standard deviation across random seeds. Reported variability is descriptive and should not be interpreted as a formal confidence interval.

---

## 📈 Experimental Results

### Selected Adversarial Robustness Benchmark

The following results were obtained using the full UNSW-NB15 training and testing splits, averaged across three random seeds.

**Experimental configuration:**

- Non-IID client data distribution
- Sign-flip model-update perturbation
- One malicious client out of five
- Twelve training rounds
- Macro F1-score evaluation

| Experimental Scenario | Macro F1-Score |
|---|---:|
| Clean FedAvg | 78.65% |
| FedAvg Under Model Poisoning | 38.00% |
| Coordinate-wise Median Under Model Poisoning | 77.10% |

### Key Research Findings

- The selected poisoning scenario reduced FedAvg macro F1-score by 40.65 percentage points relative to the clean baseline.
- Coordinate-wise median aggregation improved macro F1-score by 39.10 percentage points compared with poisoned FedAvg.
- The defended model achieved approximately 98% of the clean baseline macro F1-score.
- The results demonstrate substantial performance recovery under the selected experimental conditions.

These findings do not establish universal resistance to adversarial attacks. Defense effectiveness depends on the attack configuration, client distribution, model architecture, and aggregation strategy.

---

## 📐 Evaluation Metrics

| Metric | Purpose |
|---|---|
| Macro F1-Score | Evaluates balanced classification performance across both classes |
| Attack Recall | Measures the proportion of malicious records correctly detected |
| Attack Precision | Measures the reliability of attack predictions |
| ROC-AUC | Evaluates discrimination between normal and malicious traffic |
| False-Positive Rate | Measures normal records incorrectly classified as attacks |
| Category-Specific Recall | Evaluates detection performance across known attack categories |
| Sample Standard Deviation | Measures variability across experimental seeds |
| Estimated Communication Cost | Estimates model-vector communication requirements |

---

## 🖥️ Interactive Research Dashboard

FEDSHIELD provides six dedicated dashboard sections.

### 1. Executive Summary

- Research question
- Dataset statistics
- Clean and adversarial model comparison
- Aggregation performance visualization
- Statistical variability across random seeds

### 2. Defense Benchmark

- Aggregation algorithm comparison
- Detection performance metrics
- False-positive analysis
- Attack recall versus false-positive visualization
- Downloadable experimental results

### 3. Learning Curves

- Round-by-round performance analysis
- Comparison of aggregation strategies
- Global model learning trajectories

### 4. Client Heterogeneity

- IID and Non-IID distribution comparison
- Client-level attack proportions
- Training record distribution
- Random-seed selection

### 5. Attack Categories

- Category-specific attack recall
- Defensive aggregation comparison
- Detection performance under selected adversarial scenarios

### 6. Research Methodology

- Experimental configuration
- Dataset metadata
- Reproducibility information
- Communication estimation methodology
- Research limitations

**Explore the dashboard:** https://fedshieldd.streamlit.app

---

## 🛠️ Technology Stack

| Technology | Application |
|---|---|
| Python | Core research implementation |
| NumPy | Numerical computation and model aggregation |
| Pandas | Dataset processing and experimental analysis |
| Scikit-learn | Machine learning and evaluation |
| Streamlit | Interactive research dashboard |
| Plotly | Interactive scientific visualization |
| GitHub | Source code and research documentation |
| Streamlit Community Cloud | Public application deployment |

---

## 📂 Repository Structure

```text
FEDSHIELD/
│
├── app.py
├── train.py
├── requirements.txt
├── README.md
│
└── results/
    ├── categories.csv
    ├── clients.csv
    ├── metadata.json
    └── metrics.csv
```

### File Descriptions

| File | Purpose |
|---|---|
| app.py | Interactive Streamlit research dashboard |
| train.py | Federated training and experimental evaluation pipeline |
| requirements.txt | Python package dependencies |
| categories.csv | Attack-category evaluation results |
| clients.csv | Client data-distribution statistics |
| metadata.json | Experimental configuration and dataset metadata |
| metrics.csv | Round-level experimental performance metrics |
| README.md | Project documentation |

The original dataset is maintained locally and is not redistributed through this repository.

---

## 🚀 Installation and Local Execution

### Step 1 — Clone the Repository

```bash
git clone https://github.com/yatharth10-coder/FEDSHIELD.git
cd FEDSHIELD
```

### Step 2 — Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 3 — Launch the Research Dashboard

```bash
python -m streamlit run app.py
```

The dashboard uses the saved experimental results. Downloading the dataset or retraining the models is not required to explore the existing results.

---

## 🔁 Reproducing the Research Experiments

Download the official UNSW-NB15 training and testing CSV files.

Create a local data directory with the following structure:

```text
data/
├── UNSW_NB15_training-set.csv
└── UNSW_NB15_testing-set.csv
```

Run the complete experimental pipeline:

```bash
python train.py
```

To explicitly specify the default experimental configuration:

```bash
python train.py --rounds 12 --seeds 42 43 44
```

For a lightweight pipeline verification:

```bash
python train.py --rounds 2 --seeds 42 --limit 3000 --output smoke_results
```

The lightweight configuration is intended exclusively for functional testing and should not be reported as a full benchmark experiment.

Training runtime depends on available computational resources.

---

## 🔐 Cybersecurity Research Relevance

FEDSHIELD explores the intersection of several emerging cybersecurity research areas:

- Federated Learning Security
- Adversarial Machine Learning
- Artificial Intelligence Security
- Network Intrusion Detection
- Model Poisoning
- Robust Distributed Learning
- Collaborative Cyber Defense
- Privacy-Aware Machine Learning
- Security-Oriented Statistical Evaluation
- Trustworthy Artificial Intelligence

The framework provides an experimental foundation for investigating how collaborative AI systems behave when some participants cannot be trusted.

---

## ⚠️ Research Limitations

FEDSHIELD is an academic research prototype and has the following limitations:

- Federated learning is simulated within a single process.
- Client organizations are simulated rather than physically distributed.
- Preprocessing is centralized and fitted using training data.
- Formal differential privacy and secure aggregation are not implemented.
- Model-update perturbations represent selected synthetic adversarial scenarios.
- Evaluation uses a fixed UNSW-NB15 benchmark split.
- External dataset generalization has not been established.
- Communication costs are estimated rather than measured over a physical network.
- Repeated random seeds provide descriptive variability, not comprehensive statistical validation.
- Robust aggregation does not guarantee protection against every adversarial strategy.
- The dashboard visualizes offline experimental results rather than monitoring live network traffic.

The project is intended for research, education, and experimental evaluation, not production cybersecurity deployment.

---

## 🔭 Potential Future Research Directions

- Differentially private federated learning.
- Cryptographic secure aggregation.
- Byzantine-resilient learning algorithms.
- Adaptive malicious-client detection.
- Federated deep neural networks.
- Cross-dataset generalization experiments.
- Real distributed client-server environments.
- Communication-efficient federated optimization.
- Explainable federated intrusion detection.
- Adaptive adversarial robustness evaluation.

These directions represent potential extensions rather than currently implemented features.

---

## 📚 Research References

1. Moustafa, N., and Slay, J. (2015). *UNSW-NB15: A Comprehensive Data Set for Network Intrusion Detection Systems.*

2. McMahan, B., et al. (2017). *Communication-Efficient Learning of Deep Networks from Decentralized Data.* AISTATS.  
   https://proceedings.mlr.press/v54/mcmahan17a.html

3. Yin, D., et al. (2018). *Byzantine-Robust Distributed Learning: Towards Optimal Statistical Rates.* ICML.  
   https://proceedings.mlr.press/v80/yin18a.html

4. Kairouz, P., et al. (2021). *Advances and Open Problems in Federated Learning.*  
   https://arxiv.org/abs/1912.04977

5. UNSW-NB15 Official Dataset Documentation.  
   https://research.unsw.edu.au/projects/unsw-nb15-dataset

---

## 👨‍💻 Author

**Yatharth Ganeshe**

Bachelor of Computer Applications (BCA)  
Amity University Mumbai, India

**Research Interests**

Cybersecurity | Artificial Intelligence Security | Federated Learning | Adversarial Machine Learning | Network Security

**GitHub:** https://github.com/yatharth10-coder

**Project:** FEDSHIELD — Federated AI Security Lab

**Development:** December 2026

---

## 🤝 Acknowledgements

Acknowledgement is extended to the UNSW-NB15 dataset researchers, the open-source machine learning community, and the researchers whose foundational work on federated learning and robust aggregation informed this project.

The implementation and documentation were developed with AI-assisted programming support. Experimental results were generated by executing the research pipeline on the UNSW-NB15 dataset.

---

## 📌 Research Disclaimer

FEDSHIELD is developed for academic research, cybersecurity education, and defensive machine learning experimentation.

All adversarial scenarios are controlled model-update simulations. The project does not conduct attacks against external networks, organizations, or computer systems.

This repository represents an undergraduate research prototype and is not a peer-reviewed publication or certified production security solution.

---

### FEDSHIELD — Investigating Robustness, Trust, and Security in Collaborative Artificial Intelligence.


---

## 📸 Research Dashboard Screenshots

The following screenshots showcase the experimental capabilities, adversarial robustness analysis, and interactive research visualizations of FEDSHIELD.

### 1. Executive Research Overview

Research objectives, dataset statistics, experimental configuration, and key performance results.

![Executive Research Overview](screenshot/Screenshot%202026-12-06%20162651.png)

---

### 2. Robust Aggregation Performance

Comparative evaluation of five aggregation strategies under simulated adversarial model updates.

![Aggregation Performance](screenshot/Screenshot%202026-12-06%20162709.png)

---

### 3. Adversarial Defense Benchmark

Detailed performance comparison using Macro F1, Attack Recall, Precision, ROC-AUC, and False-Positive Rate.

![Defense Benchmark](screenshot/Screenshot%202026-12-06%20162732.png)

---

### 4. Attack Detection vs. False Alarms

Visualization of the trade-off between attack detection effectiveness and false-positive rates.

![Detection vs False Alarms](screenshot/Screenshot%202026-12-06%20162747.png)

---

### 5. Federated Learning Curves

Round-by-round performance evaluation across twelve federated learning rounds.

![Learning Curves](screenshot/Screenshot%202026-12-06%20162806.png)

---

### 6. Client Data Heterogeneity

Comparative visualization of IID and Non-IID data distributions across five simulated clients.

![Client Heterogeneity](screenshot/Screenshot%202026-12-06%20162831.png)

---

### 7. Client-Level Statistical Analysis

Detailed distribution of training records and attack proportions across federated clients.

![Client Distribution](screenshot/Screenshot%202026-12-06%20162845.png)

---

### 8. Attack Category Detection Analysis

Category-specific binary detection recall across nine cybersecurity attack categories.

![Attack Categories](screenshot/Screenshot%202026-12-06%20162856.png)

---

### 9. Experimental Methodology and Reproducibility

Experimental parameters, feature dimensions, random seeds, computational runtime, and research limitations.

![Research Methodology](screenshot/Screenshot%202026-12-06%20162911.png)

---

## 🌐 Explore FEDSHIELD Live

[![Live Dashboard](https://img.shields.io/badge/Launch-FEDSHIELD_Live_Dashboard-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://fedshieldd.streamlit.app)

All visualizations represent offline experimental results obtained using the UNSW-NB15 benchmark dataset.

---

