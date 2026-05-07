import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

# Load dataset
df = pd.read_csv("wifi_security_dataset.csv")

# Features and target
X = df.drop("Risk_Class", axis=1)
y = df["Risk_Class"]

# Convert categorical security type into numeric columns
X = pd.get_dummies(X, columns=["Security_Type"])

# Encode target labels
label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y_encoded,
    test_size=0.2,
    random_state=42,
    stratify=y_encoded
)

# ML model
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    max_depth=8
)

model.fit(X_train, y_train)

# Evaluation
predictions = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, predictions))
print(classification_report(
    y_test,
    predictions,
    target_names=label_encoder.classes_
))

# Save model files
joblib.dump(model, "wifi_model.pkl")
joblib.dump(label_encoder, "label_encoder.pkl")
joblib.dump(list(X.columns), "columns.pkl")

print("Model trained and saved successfully.")