# ==========================================
# CYBERSHIELD AI
# URL-BASED RANDOM FOREST MODEL
# ==========================================

import pandas as pd
import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    roc_auc_score
)


# ==========================================
# STEP 1: LOAD DATASET
# ==========================================

print("=" * 60)
print("CYBERSHIELD AI - URL MODEL TRAINING")
print("=" * 60)

print("\nLoading dataset...")

df = pd.read_csv("dataset/phishing.csv")

print("Dataset loaded successfully!")
print("Dataset shape:", df.shape)


# ==========================================
# STEP 2: SELECT URL-BASED FEATURES
# ==========================================

features = [
    "URLLength",
    "DomainLength",
    "IsDomainIP",
    "NoOfSubDomain",
    "HasObfuscation",
    "NoOfObfuscatedChar",
    "ObfuscationRatio",
    "NoOfLettersInURL",
    "LetterRatioInURL",
    "NoOfDegitsInURL",
    "DegitRatioInURL",
    "NoOfEqualsInURL",
    "NoOfQMarkInURL",
    "NoOfAmpersandInURL",
    "NoOfOtherSpecialCharsInURL",
    "SpacialCharRatioInURL",
    "IsHTTPS"
]

X = df[features]
y = df["label"]


print("\nNumber of URL features:", len(features))

print("\nFeatures being used:")

for feature in features:
    print("-", feature)


# ==========================================
# STEP 3: CHECK DATA
# ==========================================

print("\nChecking missing values...")

missing_values = X.isnull().sum().sum()

print("Total missing feature values:", missing_values)

print("\nTarget distribution:")
print(y.value_counts())


# ==========================================
# STEP 4: SPLIT DATA
# ==========================================

print("\nSplitting dataset...")

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining samples:", len(X_train))
print("Testing samples:", len(X_test))


# ==========================================
# STEP 5: CREATE RANDOM FOREST
# ==========================================

print("\nCreating Random Forest model...")

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)

print("Random Forest created successfully.")


# ==========================================
# STEP 6: TRAIN MODEL
# ==========================================

print("\nTraining model...")
print("This may take a little while...")

model.fit(X_train, y_train)

print("\nModel training completed!")


# ==========================================
# STEP 7: MAKE PREDICTIONS
# ==========================================

print("\nMaking predictions...")

y_pred = model.predict(X_test)

y_probability = model.predict_proba(X_test)[:, 1]


# ==========================================
# STEP 8: ACCURACY
# ==========================================

accuracy = accuracy_score(y_test, y_pred)

print("\n" + "=" * 60)
print("MODEL PERFORMANCE")
print("=" * 60)

print(f"\nAccuracy: {accuracy * 100:.2f}%")


# ==========================================
# STEP 9: CLASSIFICATION REPORT
# ==========================================

print("\nClassification Report:")

print(
    classification_report(
        y_test,
        y_pred,
        target_names=["Phishing", "Legitimate"]
    )
)


# ==========================================
# STEP 10: CONFUSION MATRIX
# ==========================================

cm = confusion_matrix(y_test, y_pred)

print("Confusion Matrix:")

print(cm)

print("\nMatrix interpretation:")

print("True Negatives :", cm[0][0])
print("False Positives:", cm[0][1])
print("False Negatives:", cm[1][0])
print("True Positives  :", cm[1][1])


# ==========================================
# STEP 11: ROC-AUC
# ==========================================

roc_auc = roc_auc_score(
    y_test,
    y_probability
)

print(f"\nROC-AUC Score: {roc_auc:.4f}")


# ==========================================
# STEP 12: FEATURE IMPORTANCE
# ==========================================

importance = pd.DataFrame({
    "Feature": features,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print("\nFeature Importance:")

print(
    importance.to_string(index=False)
)


# ==========================================
# STEP 13: SAVE URL MODEL
# ==========================================

print("\nSaving URL-based model...")

os.makedirs("models", exist_ok=True)

model_path = "models/phishing_url_model.pkl"

joblib.dump(model, model_path)


# ==========================================
# STEP 14: SAVE FEATURE LIST
# ==========================================

feature_path = "models/url_features.pkl"

joblib.dump(features, feature_path)


print("\nModel saved successfully!")

print("Model:", model_path)
print("Features:", feature_path)


# ==========================================
# COMPLETE
# ==========================================

print("\n" + "=" * 60)
print("CYBERSHIELD AI URL MODEL READY!")
print("=" * 60)