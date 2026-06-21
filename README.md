# Spam Email Classifier

A simple NLP-based spam detection project that classifies email or SMS messages as Spam or Not Spam.

## Features

* Text preprocessing using NLTK
* Stopword removal and stemming
* TF-IDF vectorization
* Multinomial Naive Bayes classifier
* Streamlit web interface
* Real-time spam prediction

## Technologies Used

* Python
* Pandas
* Scikit-learn
* NLTK
* Streamlit

## Workflow

1. Load and clean the dataset
2. Preprocess text data
3. Convert text into numerical vectors using TF-IDF
4. Train a Multinomial Naive Bayes model
5. Predict whether a message is spam or not
6. Display results through a Streamlit interface

## Model Performance

* Accuracy: 96%

## Run Locally

Install dependencies:

pip install -r requirements.txt

Run the application:

streamlit run app.py

