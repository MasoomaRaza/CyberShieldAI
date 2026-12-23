import pandas as pd

from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.ensemble import RandomForestClassifier


# ==========================================
# CYBERSHIELD AI
# CROSS-VALIDATION
# ==========================================

print("=" * 50)
print("     CYBERSHIELD AI - CROSS VALIDATION")
print("=" * 50)


# ==========================================
# STEP 1: LOAD DATASET
# ==========================================

print("\nLoading dataset...")

df = pd.read_csv("dataset/phishing.csv")

print(f"Total dataset rows: {len(df):,}")


# ==========================================
# STEP 2: SELECT FEATURES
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


# ==========================================
# STEP 3: CREATE SAMPLE
# ==========================================

print("\nCreating representative sample...")

sample = df.sample(
    n=50000,
    random_state=42
)

X = sample[features]
y = sample["label"]

print(f"Sample size: {len(sample):,}")
print(f"Number of features: {len(features)}")


# ==========================================
# STEP 4: CREATE CROSS-VALIDATION
# ==========================================

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)


# ==========================================
# STEP 5: CREATE MODEL
# ==========================================

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)


# ==========================================
# STEP 6: RUN CROSS-VALIDATION
# ==========================================

print("\nStarting 5-fold cross-validation...")
print("This may take a few minutes.\n")

scores = cross_val_score(
    model,
    X,
    y,
    cv=cv,
    scoring="accuracy",
    n_jobs=-1
)


# ==========================================
# STEP 7: DISPLAY RESULTS
# ==========================================

print("\nIndividual Fold Accuracy:")

for i, score in enumerate(scores, start=1):
    print(f"Fold {i}: {score * 100:.4f}%")


# ==========================================
# STEP 8: CALCULATE AVERAGE
# ==========================================

mean_accuracy = scores.mean()
std_accuracy = scores.std()


print("\nCross-Validation Results:")
print(f"Average Accuracy: {mean_accuracy * 100:.4f}%")
print(f"Standard Deviation: {std_accuracy * 100:.4f}%")


print("\n" + "=" * 50)
print("CROSS-VALIDATION COMPLETE!")
print("=" * 50)