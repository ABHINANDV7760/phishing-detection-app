import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import pickle
import os

script_dir = os.path.dirname(os.path.abspath(__file__))
data_path = os.path.join(script_dir, "dataset.csv")

data = pd.read_csv(data_path)

X = data['text']
y = data['label']

from sklearn.feature_extraction.text import TfidfVectorizer

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = RandomForestClassifier()
model.fit(X_train, y_train)

model_path = os.path.join(script_dir, "model.pkl")
vectorizer_path = os.path.join(script_dir, "vectorizer.pkl")

pickle.dump(model, open(model_path,"wb"))
pickle.dump(vectorizer, open(vectorizer_path,"wb"))

print("Model trained")
