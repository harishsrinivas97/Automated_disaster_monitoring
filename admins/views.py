from django.shortcuts import render

def adashboard(req):
    return render(req, 'admin/adashboard.html')


# views.py
from django.shortcuts import render
import pandas as pd
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, Conv1D, GlobalMaxPooling1D, Dense
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
import os

def cnn(request):
    if request.method == 'POST':
        # Load dataset
        file_path = 'D:/Disaster_monitoring/disaster_dataset/submission1.csv'  # Update path as necessary
        data = pd.read_csv(file_path)

        # Preprocess text data
        max_words = 10000  # Vocabulary size
        max_len = 100  # Max sequence length
        data['transformed_text'] = data['transformed_text'].astype(str).fillna('')  # Convert to strings, handle NaN

        # Tokenization and padding
        tokenizer = Tokenizer(num_words=max_words)
        tokenizer.fit_on_texts(data['transformed_text'])
        sequences = tokenizer.texts_to_sequences(data['transformed_text'])
        X = pad_sequences(sequences, maxlen=max_len)
        y = data['target']  # Use 'target' column for labels

        # Define CNN model
        model = Sequential([
            Embedding(input_dim=max_words, output_dim=128, input_length=max_len),
            Conv1D(128, 5, activation='relu'),
            GlobalMaxPooling1D(),
            Dense(128, activation='relu'),
            Dense(1, activation='sigmoid')
        ])

        # Compile and train model
        model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
        model.fit(X, y, epochs=5, batch_size=32, validation_split=0.2, verbose=0)

        # Predictions and metrics
        y_pred = (model.predict(X) > 0.5).astype("int32")  # Binary classification threshold
        accuracy = accuracy_score(y, y_pred)
        precision = precision_score(y, y_pred, average='binary')
        recall = recall_score(y, y_pred, average='binary')
        f1 = f1_score(y, y_pred, average='binary')

        # Pass metrics to the context
        context = {
            'accuracy': accuracy,
            'precision': precision,
            'recall': recall,
            'f1_score': f1,
        }
        return render(request, 'admin/cnn.html', context)

    return render(request, 'admin/cnn.html')  # Render initial form



from django.shortcuts import render
import pandas as pd
import os
import pickle
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

def lr(request):
    context = {}  # Initialize an empty context dictionary
    if request.method == 'POST':
        # Specify the directory containing the CSV files
        folder_path = r'D:/gait/gait_recognition/gait-dataset'  # Update to your actual folder path

        # Initialize an empty list to hold DataFrames
        dataframes = []

        # Loop through each file in the folder
        for filename in os.listdir(folder_path):
            if filename.endswith('.csv'):  # Check if the file is a CSV file
                file_path = os.path.join(folder_path, filename)  # Create the full file path
                df = pd.read_csv(file_path, delimiter='\t')  # Use '\t' if the files are tab-separated
                dataframes.append(df)  # Append DataFrame to the list

        # Concatenate all DataFrames into a single DataFrame
        data = pd.concat(dataframes, ignore_index=True)

        # Strip whitespace from column names if necessary
        data.columns = data.columns.str.strip()

        # Separate features and target variable
        X = data.drop(columns=['timestamp', 'accel_x'])  # Adjust columns as needed
        y = data['accel_x']  # Set your target variable here

        # Convert continuous target to discrete classes if needed
        threshold = 0.5  # Choose a threshold based on your problem definition
        y = (y > threshold).astype(int)  # Convert to binary classification (0 or 1)

        # Split the dataset into training and testing sets
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

        # Scale the features
        scaler = StandardScaler()
        X_train = scaler.fit_transform(X_train)
        X_test = scaler.transform(X_test)

        # Create and train the Logistic Regression model
        lr_model = LogisticRegression()
        lr_model.fit(X_train, y_train)

        # Make predictions
        y_pred = lr_model.predict(X_test)

        # Calculate metrics
        accuracy = accuracy_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred, average='macro')
        recall = recall_score(y_test, y_pred, average='macro')
        f1 = f1_score(y_test, y_pred, average='macro')

    

        # Pass metrics to the context
        context = {
            'accuracy': accuracy,
            'precision': precision,
            'recall': recall,
            'f1_score': f1,
        }

    # Render the same template for GET or POST, passing the context
        return render(request, 'admin/lr.html', context)
    return render(request, 'admin/lr.html')


from django.shortcuts import render
import pandas as pd
import os
import pickle
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

def rf(request):
    context = {}  # Initialize an empty context dictionary
    if request.method == 'POST':
        # Specify the directory containing the CSV files
        folder_path = r'D:/gait/gait_recognition/gait-dataset'  # Update to your actual folder path

        # Initialize an empty list to hold DataFrames
        dataframes = []

        # Loop through each file in the folder
        for filename in os.listdir(folder_path):
            if filename.endswith('.csv'):  # Check if the file is a CSV file
                file_path = os.path.join(folder_path, filename)  # Create the full file path
                df = pd.read_csv(file_path, delimiter='\t')  # Use '\t' if the files are tab-separated
                dataframes.append(df)  # Append DataFrame to the list

        # Concatenate all DataFrames into a single DataFrame
        data = pd.concat(dataframes, ignore_index=True)

        # Strip whitespace from column names if necessary
        data.columns = data.columns.str.strip()

        # Separate features and target variable
        X = data.drop(columns=['timestamp', 'accel_x'])  # Adjust columns as needed
        y = data['accel_x']  # Set your target variable here

        # Convert continuous target to discrete classes if needed
        threshold = 0.5  # Choose a threshold based on your problem definition
        y = (y > threshold).astype(int)  # Convert to binary classification (0 or 1)

        # Split the dataset into training and testing sets
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

        # Scale the features
        scaler = StandardScaler()
        X_train = scaler.fit_transform(X_train)
        X_test = scaler.transform(X_test)

        # Create and train the Random Forest model
        rf_model = RandomForestClassifier(n_estimators=100, random_state=42)  # You can adjust parameters as needed
        rf_model.fit(X_train, y_train)

        # Make predictions
        y_pred = rf_model.predict(X_test)

        # Calculate metrics
        accuracy = accuracy_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred, average='macro')
        recall = recall_score(y_test, y_pred, average='macro')
        f1 = f1_score(y_test, y_pred, average='macro')

       

        # Pass metrics to the context
        context = {
            'accuracy': accuracy,
            'precision': precision,
            'recall': recall,
            'f1_score': f1,
        }

    # Render the same template for GET or POST, passing the context
        return render(request, 'admin/rf.html', context)
    return render(request, 'admin/rf.html')



