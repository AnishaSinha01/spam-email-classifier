import streamlit as st
import pickle

import nltk
import re
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer

from ui import apply_styles
apply_styles()


model = pickle.load(open('spam_model.pkl', 'rb'))
tfidf = pickle.load(open('tfidf_vectorizer.pkl', 'rb'))

st.markdown(
    "<h1 style='text-align:center;'>Spam Detection</h1>",
    unsafe_allow_html=True
)

st.space()
st.space()

message = st.text_area("Enter Email/SMS", height = 250)

try:
    stopwords.words('english')
except:
    nltk.download('stopwords')

stop_words = set(stopwords.words('english'))
stemmer = PorterStemmer()

def preprocess(text):
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)

    tokens = word_tokenize(text)

    tokens = [
        stemmer.stem(word)
        for word in tokens
        if word not in stop_words
    ]

    return " ".join(tokens)



if st.button("Check", width='stretch', type='primary'):
    if message == "" :
        st.error("Enter the text")
    else:
        processed_message = preprocess(message)

        vector = tfidf.transform([processed_message])

        prediction = model.predict(vector)

        if prediction[0] == 1:
            st.error("⚠️ This message is likely Spam")
        else:
            st.success("✔️ This message is Not Spam")