from django.shortcuts import render

def udashboard(req):
    return render(req, 'user/udashboard.html')


# # Load the model and scaler
# import numpy as np
# import pickle
# import tensorflow as tf
# from tensorflow.keras.preprocessing.sequence import pad_sequences
# from django.shortcuts import render

# # Combined function to load the CNN model, process input, and make predictions
# import numpy as np
# import pickle
# import tensorflow as tf
# from tensorflow.keras.preprocessing.sequence import pad_sequences
# from django.shortcuts import render
# from tensorflow.keras.models import load_model
# import tensorflow as tf
# from tensorflow.keras.preprocessing.sequence import pad_sequences
# import re
# import joblib
# import os
# from django.shortcuts import render

# # Define the model path
# model_path = "D:/Disaster_monitoring/disaster_dataset/"

# # Ensure the model path exists
# if not os.path.isdir(model_path):
#     raise OSError(f"Model directory not found at {model_path}. Please verify the path.")

# # Load the saved model
# model = tf.keras.models.load_model(model_path)

# # Define the tokenizer path
# tokenizer_path = "D:/Disaster_monitoring/disaster_dataset/tokenize2.pkl"

# # Ensure the tokenizer file exists
# if not os.path.isfile(tokenizer_path):
#     raise OSError(f"Tokenizer file not found at {tokenizer_path}. Please verify the path.")


# # Load the tokenizer using joblib
# tokenizer = joblib.load(tokenizer_path)


# def prediction(request):
#     prediction_result = None

#     if request.method == 'POST':
#         # Fetch location and transformed_text from the request
#         location = request.POST.get('location', '')
#         transformed_text = request.POST.get('transformed_text', '')

#         # Combine the location and text and clean it
#         input_text = f"{location} {transformed_text}".strip().lower()
#         input_text = re.sub(r'http\S+|[^a-zA-Z0-9 ]', '', input_text)  # Remove URLs, special chars

#         # Convert the text to sequences and pad them
#         max_len = 100  # This should match the max_len used during training
#         text_sequence = tokenizer.texts_to_sequences([input_text])
#         padded_text = pad_sequences(text_sequence, maxlen=max_len, padding='post')

#         # Get the prediction from the model
#         prediction_value = model.predict(padded_text)[0][0]
#         print(f"Prediction Value: {prediction_value}")  # Debug line to check the prediction output

#         # Define the threshold for classification
#         threshold = 0.5  # Adjust based on the model's performance
#         prediction_result = 'Disaster' if prediction_value >= threshold else 'Not Disaster'

#     # Render the result in the template
#     return render(request, 'user/prediction.html', {
#         'prediction_result': prediction_result
#     })

import os
import re
import joblib
import tensorflow as tf
from tensorflow.keras.preprocessing.sequence import pad_sequences
from django.shortcuts import render

# Global variables (lazy loaded)
MODEL = None
TOKENIZER = None

# Base directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Paths
MODEL_PATH = os.path.join(BASE_DIR, "D:\Disaster_monitoring\disaster_dataset\cnn_text_classification_model2.h5")
TOKENIZER_PATH = os.path.join(BASE_DIR, "disaster_dataset", "tokenize2.pkl")


def load_ml_assets():
    """
    Lazy load model and tokenizer
    """
    global MODEL, TOKENIZER

    if MODEL is None:
        if not os.path.isfile(MODEL_PATH):
            raise OSError(f"Model file not found at {MODEL_PATH}")
        MODEL = tf.keras.models.load_model(MODEL_PATH)

    if TOKENIZER is None:
        if not os.path.isfile(TOKENIZER_PATH):
            raise OSError(f"Tokenizer file not found at {TOKENIZER_PATH}")
        TOKENIZER = joblib.load(TOKENIZER_PATH)

    return MODEL, TOKENIZER


def preprocess_text(location, transformed_text):
    input_text = f"{location} {transformed_text}".lower()
    input_text = re.sub(r'http\S+|[^a-zA-Z0-9 ]', '', input_text)
    return input_text


def prediction(request):
    prediction_result = None

    if request.method == 'POST':
        location = request.POST.get('location', '')
        transformed_text = request.POST.get('transformed_text', '')

        # Load model & tokenizer only when needed
        model, tokenizer = load_ml_assets()

        # Preprocess
        input_text = preprocess_text(location, transformed_text)

        # Tokenize & pad
        max_len = 100
        seq = tokenizer.texts_to_sequences([input_text])
        padded_text = pad_sequences(seq, maxlen=max_len, padding='post')

        # Predict
        prediction_value = model.predict(padded_text)[0][0]
        print("Prediction Value:", prediction_value)

        threshold = 0.5
        prediction_result = 'Disaster' if prediction_value >= threshold else 'Not Disaster'

    return render(request, 'user/prediction.html', {
        'prediction_result': prediction_result
    })
