# Network Traffic Analysis & Intelligent Mitigation Using Machine Learning

## 📌 Project Overview

Network Traffic Analysis & Intelligent Mitigation Using Machine Learning is a cybersecurity-focused web application designed to detect, classify and analyze malicious network traffic using machine learning.

The system uses a Random Forest classifier to identify different types of network attacks, provide root cause analysis, recommend appropriate mitigation strategies and simulate network performance before and after mitigation.

The application serves as an intelligent decision-support system for network administrators and cybersecurity analysts.

## 🎯 Project Objectives

- Detect malicious network traffic using machine learning.
- Perform multi-class network attack classification.
- Identify possible causes of network attacks.
- Recommend attack-specific mitigation strategies.
- Evaluate simulated network performance after mitigation.
- Provide an interactive and user-friendly dashboard.
- Reduce manual network traffic analysis.

## ✨ Key Features

- Multi-class attack detection
- Automated data preprocessing
- Random Forest classification
- Prediction confidence score
- Attack severity classification
- Root cause analysis
- Intelligent mitigation recommendations
- Network performance comparison
- Interactive data visualization
- CSV dataset upload and analysis

## 🛡️ Supported Attack Categories

| Attack Type | Description | Recommended Mitigation |
|---|---|---|
| BENIGN | Normal network traffic | No action required |
| DDoS | Excessive traffic targeting network services | Rate limiting and firewall filtering |
| PortScan | Suspicious network port scanning | IP blocking and firewall rules |
| Brute Force | Repeated authentication attempts | Account lockout and CAPTCHA |
| Web Attack | Attacks targeting web applications | Web Application Firewall (WAF) |

## 🛠️ Technology Stack

### Programming Language

- Python

### Machine Learning

- Random Forest Classifier
- Scikit-learn
- Pandas
- NumPy
- Joblib

### Backend Development

- Flask

### Frontend Development

- HTML5
- CSS3
- JavaScript
- Bootstrap

### Data Visualization

- Chart.js
- Matplotlib
- Seaborn

### Network Analysis Tools

- Wireshark
- CICFlowMeter

## 🏗️ System Architecture

```text
              User
                |
                v
       Network Traffic Dataset
                |
                v
        Flask Web Application
                |
                v
         Data Preprocessing
                |
                v
          Feature Scaling
                |
                v
       Random Forest Classifier
                |
                v
         Attack Classification
                |
                v
          Root Cause Analysis
                |
                v
       Mitigation Recommendation
                |
                v
        Performance Evaluation
                |
                v
        Interactive Dashboard
```

## 📊 Datasets

The project report references the following standard intrusion detection datasets:

### CICIDS2017

A network intrusion detection dataset containing normal network traffic and various modern cyberattacks.

### UNSW-NB15

A cybersecurity research dataset containing normal and malicious network traffic records.

### Network Traffic Features

- Flow duration
- Total forward packets
- Total backward packets
- Packet length
- Flow bytes per second
- Packet rate
- Network traffic statistics

## ⚙️ Machine Learning Workflow

### 1. Data Collection

Network traffic data is collected from labelled intrusion detection datasets in CSV format.

### 2. Data Preprocessing

The preprocessing pipeline includes:

- Handling missing values
- Removing duplicate records
- Feature selection
- Label encoding
- Feature scaling using StandardScaler

### 3. Dataset Splitting

The documented train-test split is:

- Training data: 80%
- Testing data: 20%

### 4. Model Training

The Random Forest classifier is trained using labelled network traffic data to identify patterns associated with different attack categories.

### 5. Model Evaluation

The model is evaluated using:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion matrix

### 6. Model Serialization

The trained model and preprocessing components are saved using Joblib.

```text
model.pkl
scaler.pkl
label_encoder.pkl
```

### 7. Model Integration

The trained machine learning model is integrated with the Flask backend to analyze uploaded network traffic datasets and generate predictions.

## 🧠 Why Random Forest?

Random Forest is a supervised ensemble machine learning algorithm that combines multiple decision trees to generate reliable predictions.

It was selected because of its:

- Support for multi-class classification
- Ability to handle complex datasets
- Reduced risk of overfitting compared with individual decision trees
- Ability to handle multiple network traffic features
- Prediction probability estimation
- Efficient CPU-based execution

## 📈 Network Performance Evaluation

The system simulates mitigation effects and compares the following network performance metrics.

| Metric | Description |
|---|---|
| Packet Rate | Number of packets transmitted per second |
| Throughput | Amount of data transferred per unit of time |
| Latency | Time delay during network communication |

The comparison helps network administrators understand the potential effectiveness of recommended mitigation strategies.

## 🖥️ Dashboard

The interactive dashboard provides:

- Predicted attack category
- Prediction confidence score
- Attack severity level
- Root cause analysis
- Mitigation recommendations
- Attack distribution charts
- Before-and-after performance graphs

## 🚀 Getting Started

### Prerequisites

- Python 3.x
- Git
- pip
- Minimum 8 GB RAM recommended for basic development and testing

### Clone the Repository

```bash
git clone https://github.com/kothakapuranjith-lab/network-traffic-ml.git
```

### Navigate to the Project Directory

```bash
cd network-traffic-ml
```

### Create a Virtual Environment

```bash
python -m venv venv
```

### Activate the Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install flask pandas numpy scikit-learn joblib matplotlib seaborn
```

### Run the Application

Locate the Flask application entry point inside the repository and execute it using Python.

For example, if the entry point is `webapp/app.py`:

```bash
python webapp/app.py
```

Open the local address displayed in the terminal using your web browser.

## 🌍 Real-World Applications

- Enterprise network security
- Cybersecurity monitoring
- Educational institutions
- Data centers
- Cloud infrastructure
- Network administration
- Intrusion detection research
- Security decision-support systems

## ⚠️ Current Limitations

- The current system analyzes offline network traffic datasets.
- Live network packet capture is not implemented.
- Detection performance depends on training data quality.
- The model supports a limited number of attack categories.
- Mitigation strategies are recommended and simulated rather than automatically enforced on real network devices.
- Simulated performance improvements require real-world validation.

## 🔮 Future Enhancements

- Real-time network traffic monitoring
- Live packet capture integration
- Automated firewall integration
- Advanced deep learning models
- Continuous model retraining
- Cloud-based deployment
- Additional attack classification categories
- Real-time security alerts
- Integration with enterprise security platforms

## 🎓 Academic Information

**Project Type:** Industry-Oriented Mini Project

**Department:** Computer Science and Engineering

**Institution:** CMR Technical Campus

**Academic Year:** 2025–2026

### Project Team

- K. Ranjith Reddy
- B. Bharath Abhinav
- M. Goutham

### Project Guide

Mrs. T. Vasavi — Assistant Professor

## 📚 References

- CICIDS2017 Intrusion Detection Dataset
- UNSW-NB15 Dataset
- Scikit-learn Documentation
- Flask Documentation
- Random Forest — Leo Breiman, 2001

## 🤝 Contributions

Suggestions, improvements and feedback are welcome. Contributions can be proposed through GitHub issues and pull requests.

## ⭐ Conclusion

This project demonstrates the integration of machine learning, cybersecurity and full-stack web development to create an intelligent network intrusion detection and mitigation recommendation system.

By combining attack classification, root cause analysis, mitigation recommendations and performance visualization, the system provides a practical foundation for future intelligent network security solutions.

---

**Developed using Python, Machine Learning and Flask.**
