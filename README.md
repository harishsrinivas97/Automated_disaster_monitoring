# Automated Disaster Monitoring System

## Overview

The Automated Disaster Monitoring System is a web-based application designed to identify and monitor disaster-related information using Machine Learning and Natural Language Processing (NLP).

The system analyzes text data such as social media posts and classifies whether the content is related to a disaster event. This helps authorities, organizations, and emergency response teams quickly identify potential disasters and respond effectively.

---

## Features

* Disaster tweet classification using Deep Learning
* Natural Language Processing (NLP) based text preprocessing
* Real-time prediction of disaster-related content
* User-friendly web interface
* Django-based backend
* TensorFlow/Keras CNN model integration
* Dataset management and analysis
* Disaster monitoring dashboard

---

## Technology Stack

### Backend

* Python
* Django 4.2

### Machine Learning

* TensorFlow
* Keras
* Scikit-learn
* NLTK
* NumPy
* Pandas

### Database

* MySQL

### Frontend

* HTML
* CSS
* Bootstrap
* JavaScript

---

## Project Structure

```text
Automated_disaster_monitoring/
│
├── admins/
├── users/
├── mains/
├── assets/
├── media/
├── disaster_dataset/
│   ├── train.csv
│   ├── test.csv
│   ├── tokenizer.pkl
│   ├── tokenize2.pkl
│   ├── cnn_text_classification_model.h5
│   └── cnn_text_classification_model2.h5
│
├── manage.py
├── requirements.txt
└── README.md
```

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/harishsrinivas97/Automated_disaster_monitoring.git
cd Automated_disaster_monitoring
```

### 2. Create Virtual Environment

```bash
python -m venv myvenv
```

### 3. Activate Virtual Environment

Windows:

```bash
myvenv\Scripts\activate
```

Linux/macOS:

```bash
source myvenv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r req.txt
```

### 5. Configure Database

Update database settings in:

```python
settings.py
```

with your MySQL credentials.

### 6. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Start the Server

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

---

## Machine Learning Model

The project uses a Convolutional Neural Network (CNN) model trained on disaster-related tweets.

### Workflow

1. Data Collection
2. Text Cleaning
3. Tokenization
4. Feature Extraction
5. CNN Training
6. Prediction
7. Disaster Classification

---

## Dataset

The dataset contains disaster and non-disaster tweets used for training and testing the model.

Files:

* train.csv
* test.csv
* tokenizer.pkl
* tokenize2.pkl

---

## Future Enhancements

* Real-time Twitter/X integration
* Disaster location detection
* Interactive map visualization
* SMS and Email alerts
* AI-powered severity prediction
* Multi-language disaster detection

---

## Author

Harish Srinivas

GitHub:
https://github.com/harishsrinivas97

---

## License

This project is developed for educational and research purposes.
