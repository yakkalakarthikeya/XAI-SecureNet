# AI-Based Real-Time Wi-Fi Threat Detection with Explainable AI

## Overview

AI-Based Real-Time Wi-Fi Threat Detection with Explainable AI is a cybersecurity project designed to identify unsafe wireless networks using Machine Learning and Explainable AI (XAI).

The system scans nearby Wi-Fi networks in real time, analyzes wireless security behavior, predicts risk levels, and explains why a network is considered safe or dangerous.

The project helps users identify:

* Unsafe public Wi-Fi networks
* Open and unencrypted networks
* Duplicate SSID behavior
* Hidden wireless networks
* Potential Evil Twin attacks

---

## Key Features

* Real-time Wi-Fi scanning
* AI-based threat classification
* Explainable AI using SHAP
* Evil Twin attack indication
* Confidence-based predictions
* Cybersecurity reasoning engine
* Interactive dashboard interface
* Live wireless network monitoring

---

## Features Used for AI Prediction

The Machine Learning model analyzes the following wireless security features:

* Security Type
* Signal Strength
* Duplicate SSID
* Channel
* Frequency Band
* Hidden Network Status

---

## Explainable AI (XAI)

The project integrates SHAP Explainable AI to identify the most influential features behind every prediction.

Instead of only displaying prediction results, the system also explains the cybersecurity reasoning behind the classification.

Example explanations:

* Open networks lack password protection and are insecure
* Duplicate SSIDs may indicate Evil Twin attacks
* Weak signal strength may indicate suspicious access points

---

## Technologies Used

| Technology            | Purpose                |
| --------------------- | ---------------------- |
| Python                | Backend Development    |
| Flask                 | Web Framework          |
| Random Forest         | Machine Learning Model |
| SHAP                  | Explainable AI         |
| HTML/CSS/JavaScript   | Frontend Interface     |
| Pandas & Scikit-learn | Data Processing        |

---

## Risk Categories

| Risk Level | Meaning                    |
| ---------- | -------------------------- |
| Safe       | Secure wireless network    |
| Moderate   | Medium-risk network        |
| Dangerous  | Potentially unsafe network |

---

## Project Workflow

```text id="czit0q"
Wi-Fi Scan
    ↓
Feature Extraction
    ↓
Machine Learning Prediction
    ↓
SHAP Explainable AI
    ↓
Cybersecurity Reasoning
    ↓
Dashboard Display
```

---

## Installation

```bash id="pbg87k"
pip install flask pandas scikit-learn shap joblib
```

---

## Run the Project

```bash id="jxqghf"
python app.py
```

---

## Future Improvements

* Real packet-level analysis
* Advanced Evil Twin detection
* Integration with real-world wireless intrusion datasets
* Mobile application support
* Deep Learning-based threat analysis

---

## Author
Karthikeya Y

Developed as a cybersecurity and Explainable AI project focused on intelligent wireless threat detection and security awareness.
