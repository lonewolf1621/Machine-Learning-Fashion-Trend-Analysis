"""
train_fashion_ml.py

Sample code inspired by the Machine Learning Fashion Trend Analysis project.
Loads a shopping dataset and trains multiple classifiers using scikit-learn.
"""

import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics import classification_report
from sklearn.naive_bayes import GaussianNB
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier

DATA_PATH = os.path.join("data", "fashion_dataset1.csv")
TARGET_COLUMN = "target"  # adjust to your dataset

def load_data(path):
    if not os.path.exists(path):
        raise FileNotFoundError(f"Dataset not found at {path}")
    df = pd.read_csv(path).dropna()
    if TARGET_COLUMN not in df.columns:
        raise ValueError(f"{TARGET_COLUMN} not in dataset columns.")
    X = df.drop(columns=[TARGET_COLUMN])
    y = df[TARGET_COLUMN]

    # Encode categoricals
    for col in X.select_dtypes(include=["object"]).columns:
        le = LabelEncoder()
        X[col] = le.fit_transform(X[col])

    if y.dtype == "object":
        le_y = LabelEncoder()
        y = le_y.fit_transform(y)

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    return X_scaled, y

def train_and_eval(model, name, X_train, X_test, y_train, y_test):
    print(f"\n=== {name} ===")
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    print(classification_report(y_test, y_pred, digits=4))

def main():
    X, y = load_data(DATA_PATH)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )
    models = [
        (GaussianNB(), "Naive Bayes"),
        (LogisticRegression(max_iter=1000), "Logistic Regression"),
        (DecisionTreeClassifier(), "Decision Tree"),
        (KNeighborsClassifier(n_neighbors=5), "KNN"),
    ]
    for m, name in models:
        train_and_eval(m, name, X_train, X_test, y_train, y_test)

if __name__ == "__main__":
    main()
