# 🛡️ PhishGuard – Phishing URL Detection

PhishGuard is a machine-learning-based project designed to identify and classify potentially **malicious or phishing URLs**. The project uses URL-based features and a trained machine learning model to distinguish between legitimate and suspicious URLs.

## 📌 Project Overview

Phishing attacks commonly use deceptive URLs to trick users into visiting malicious websites or providing sensitive information.

PhishGuard aims to detect these potentially harmful URLs by analyzing characteristics of URLs and using machine learning to classify them.

The project includes scripts for preparing URL data, training the model, and checking URLs for potential phishing behavior.

## 🚀 Features

* Detect potentially malicious/phishing URLs
* Machine learning-based URL classification
* URL dataset preprocessing
* URL feature extraction
* Model training using a Jupyter Notebook
* URL prediction/checking through Python
* Template files for the application interface

## 🧠 How It Works

The overall workflow of PhishGuard is:

```text
URL
 ↓
URL Data Collection
 ↓
Data Preprocessing
 ↓
Feature Extraction
 ↓
Machine Learning Model
 ↓
Prediction
 ↓
Legitimate / Phishing
```

### 1. URL Data Collection

URL data is collected and prepared for machine learning.

The project includes a utility for converting URL-related data into a structured CSV format for further processing.

### 2. Feature Extraction

Different characteristics of a URL can be used as signals for phishing detection.

Examples include:

* URL length
* Number of special characters
* Domain-related characteristics
* Presence of suspicious patterns
* Character and structure-based URL features

These features are converted into numerical representations that can be used by the machine learning model.

### 3. Model Training

The prepared dataset is used to train a machine learning model.

The training process is implemented in:

```text
phisguardtrain.ipynb
```

The model learns patterns that differentiate legitimate URLs from potentially malicious URLs.

### 4. URL Checking

A URL can then be passed to the checking component:

```text
check.py
```

The trained model analyzes the URL and produces a classification indicating whether the URL is potentially legitimate or suspicious.

## 📂 Project Structure

```text
Phishguard/
│
├── templates/
│   └── Application template files
│
├── check.py
│   └── URL checking / prediction logic
│
├── phisguardtrain.ipynb
│   └── Model training and experimentation
│
├── urltocsvcont.py
│   └── URL data processing / CSV conversion
│
├── .gitignore
└── README.md
```

## 🛠️ Technologies Used

* Python
* Machine Learning
* Jupyter Notebook
* Pandas
* NumPy
* Scikit-learn
* URL Feature Engineering

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/Joshwa37/Phishguard.git
```

Navigate to the project directory:

```bash
cd Phishguard
```

Install the required Python packages:

```bash
pip install pandas numpy scikit-learn jupyter
```

## ▶️ Running the Project

### Train the Model

Open the training notebook:

```bash
jupyter notebook
```

Then open:

```text
phisguardtrain.ipynb
```

Run the notebook cells sequentially to preprocess the dataset, extract features, train the machine learning model, and evaluate the results.

### Check a URL

Run:

```bash
python check.py
```

Provide a URL when prompted or use the URL-checking functionality implemented in the script.

## 🔍 Example

```text
Input:
https://example.com

Output:
Legitimate URL
```

For a suspicious URL:

```text
Input:
https://suspicious-example.com

Output:
Potential Phishing URL
```

> The actual prediction depends on the trained model and the characteristics of the input URL.

## 🎯 Learning Objectives

This project helped explore:

* Machine learning for cybersecurity
* Phishing URL detection
* URL feature engineering
* Data preprocessing
* Binary classification
* Model training and evaluation
* Applying machine learning to real-world security problems

## 🔮 Future Improvements

Possible improvements include:

* Improving the training dataset
* Adding more URL-based features
* Comparing multiple machine learning algorithms
* Improving model accuracy and validation
* Adding real-time URL scanning
* Building a browser extension
* Adding a web-based URL detection interface
* Integrating threat-intelligence APIs
* Providing confidence scores for predictions

## 👨‍💻 Author

**Arputha Joshwa**

GitHub: https://github.com/Joshwa37
