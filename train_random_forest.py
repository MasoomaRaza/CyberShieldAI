import pandas as pd

# ==========================================
# CYBERSHIELD AI
# RANDOM FOREST TRAINING
# ==========================================

print("=" * 50)
print("       CYBERSHIELD AI - MODEL TRAINING")
print("=" * 50)


# ==========================================
# STEP 1: LOAD DATASET
# ==========================================

print("\nLoading dataset...")

df = pd.read_csv("dataset/phishing.csv")

print(f"Dataset loaded: {df.shape[0]:,} URLs")


# ==========================================
# STEP 2: SELECT FEATURES
# ==========================================

features = [
    "URLLength",
    "DomainLength",
    "IsDomainIP",
    "URLSimilarityIndex",
    "CharContinuationRate",
    "TLDLegitimateProb",
    "URLCharProb",
    "TLDLength",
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
    "IsHTTPS",
    "LineOfCode",
    "LargestLineLength",
    "HasTitle",
    "DomainTitleMatchScore",
    "URLTitleMatchScore",
    "HasFavicon",
    "Robots",
    "IsResponsive",
    "NoOfURLRedirect",
    "NoOfSelfRedirect",
    "HasDescription",
    "NoOfPopup",
    "NoOfiFrame",
    "HasExternalFormSubmit",
    "HasSocialNet",
    "HasSubmitButton",
    "HasHiddenFields",
    "HasPasswordField",
    "Bank",
    "Pay",
    "Crypto",
    "HasCopyrightInfo",
    "NoOfImage",
    "NoOfCSS",
    "NoOfJS",
    "NoOfSelfRef",
    "NoOfEmptyRef",
    "NoOfExternalRef"
]


X = df[features]
y = df["label"]


print(f"\nNumber of features: {X.shape[1]}")
print(f"Number of samples: {X.shape[0]:,}")


# ==========================================
# STEP 3: SPLIT DATA
# ==========================================

from sklearn.model_selection import train_test_split

print("\nSplitting dataset...")

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print(f"Training samples: {len(X_train):,}")
print(f"Testing samples:  {len(X_test):,}")


# ==========================================
# STEP 4: CREATE RANDOM FOREST
# ==========================================

from sklearn.ensemble import RandomForestClassifier

print("\nCreating Random Forest model...")

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)


# ==========================================
# STEP 5: TRAIN MODEL
# ==========================================

print("\nTraining model...")
print("This may take a few minutes.\n")

model.fit(X_train, y_train)

print("Model training completed!")


# ==========================================
# STEP 6: MAKE PREDICTIONS
# ==========================================

print("\nTesting model...")

y_pred = model.predict(X_test)

print("Predictions completed!")


# ==========================================
# STEP 7: BASIC ACCURACY
# ==========================================

from sklearn.metrics import accuracy_score

accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:")
print(f"{accuracy * 100:.2f}%")


print("\n" + "=" * 50)
print("RANDOM FOREST TRAINING COMPLETE!")
print("=" * 50)

# ==========================================
# STEP 5: PROFESSIONAL MODEL EVALUATION
# ==========================================

print("\n" + "=" * 50)
print("STEP 5: MODEL EVALUATION")
print("=" * 50)


# ------------------------------------------
# 5.1 PRECISION, RECALL AND F1-SCORE
# ------------------------------------------

from sklearn.metrics import classification_report

print("\nClassification Report:\n")

print(
    classification_report(
        y_test,
        y_pred,
        target_names=["Phishing", "Legitimate"]
    )
)


# ------------------------------------------
# 5.2 CONFUSION MATRIX
# ------------------------------------------

from sklearn.metrics import confusion_matrix

cm = confusion_matrix(y_test, y_pred)

print("\nConfusion Matrix:")
print(cm)


# ------------------------------------------
# 5.3 ROC-AUC SCORE
# ------------------------------------------

from sklearn.metrics import roc_auc_score

y_probability = model.predict_proba(X_test)[:, 1]

roc_auc = roc_auc_score(y_test, y_probability)

print("\nROC-AUC Score:")
print(f"{roc_auc:.4f}")


# ------------------------------------------
# 5.4 FEATURE IMPORTANCE
# ------------------------------------------

importance = pd.DataFrame({
    "Feature": features,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print("\nTop 15 Most Important Features:")

print(
    importance.head(15).to_string(index=False)
)


print("\n" + "=" * 50)
print("STEP 5 COMPLETE!")
print("=" * 50)

# ==========================================
# STEP 6: SAVE TRAINED MODEL
# ==========================================

import os
import joblib

print("\nSaving trained model...")


# Create models folder if it doesn't exist
os.makedirs("models", exist_ok=True)


# Save model
model_path = "models/phishing_model.pkl"

joblib.dump(model, model_path)


print(f"\nModel saved successfully!")
print(f"Location: {model_path}")


print("\n" + "=" * 50)
print("CYBERSHIELD AI MODEL READY!")
print("=" * 50)