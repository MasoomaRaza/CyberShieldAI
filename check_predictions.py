import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import confusion_matrix


# ==========================================
# CYBERSHIELD AI
# PREDICTION ERROR ANALYSIS
# ==========================================

print("=" * 50)
print("     CYBERSHIELD AI - ERROR ANALYSIS")
print("=" * 50)


# ==========================================
# STEP 1: LOAD DATA
# ==========================================

df = pd.read_csv("dataset/phishing.csv")


# ==========================================
# STEP 2: FEATURES
# ==========================================

features = [
    "URLLength",
    "DomainLength",
    "IsDomainIP",
    "CharContinuationRate",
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


# ==========================================
# STEP 3: TRAIN / TEST SPLIT
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


# ==========================================
# STEP 4: TRAIN MODEL
# ==========================================

print("\nTraining model...")

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)


# ==========================================
# STEP 5: PREDICT
# ==========================================

y_pred = model.predict(X_test)


# ==========================================
# STEP 6: FIND ERRORS
# ==========================================

errors = y_test != y_pred

number_of_errors = errors.sum()

total_predictions = len(y_test)

accuracy = (total_predictions - number_of_errors) / total_predictions * 100


print("\nTotal test URLs:")
print(f"{total_predictions:,}")

print("\nIncorrect predictions:")
print(f"{number_of_errors:,}")

print("\nCorrect predictions:")
print(f"{total_predictions - number_of_errors:,}")

print("\nExact accuracy:")
print(f"{accuracy:.6f}%")


# ==========================================
# STEP 7: CONFUSION MATRIX
# ==========================================

cm = confusion_matrix(y_test, y_pred)

print("\nConfusion Matrix:")
print(cm)


# ==========================================
# STEP 8: SHOW MISCLASSIFIED URLs
# ==========================================

if number_of_errors > 0:

    error_indices = y_test.index[errors]

    error_data = df.loc[
        error_indices,
        ["URL", "label"]
    ].copy()

    error_data["prediction"] = y_pred[errors]

    print("\nMisclassified URLs:")

    print(
        error_data.head(20).to_string(index=False)
    )

else:

    print("\nNo misclassified URLs found.")


print("\n" + "=" * 50)
print("ERROR ANALYSIS COMPLETE!")
print("=" * 50)