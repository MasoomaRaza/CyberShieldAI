import pandas as pd

print("Loading CyberShield AI dataset...")

df = pd.read_csv("dataset/phishing.csv")

print("\nDataset loaded successfully!")

print("\nFirst 5 rows:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nMissing values:")
print(df.isnull().sum())

import pandas as pd

print("Loading CyberShield AI dataset...")

df = pd.read_csv("dataset/phishing.csv")

print("\nDataset loaded successfully!")

print("\nFirst 5 rows:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nMissing values:")
print(df.isnull().sum())

# ==========================================
# STEP 2: CHECK LABEL DISTRIBUTION
# ==========================================

print("\nLabel distribution:")
print(df["label"].value_counts())

print("\nLabel percentages:")
print(df["label"].value_counts(normalize=True) * 100)

# Show example URLs for each label
print("\nExample URLs for each label:")

for label in sorted(df["label"].unique()):
    print(f"\nLabel {label}:")
    print(df[df["label"] == label]["URL"].head(5).to_string(index=False))

# ==========================================
# STEP 3: PREPARE DATA FOR MACHINE LEARNING
# ==========================================

print("\n" + "=" * 50)
print("STEP 3: PREPARING DATA FOR MACHINE LEARNING")
print("=" * 50)


# ------------------------------------------
# 3.1 SELECT NUMERICAL FEATURES
# ------------------------------------------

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


# ------------------------------------------
# 3.2 CREATE FEATURES (X)
# ------------------------------------------

X = df[features]


# ------------------------------------------
# 3.3 CREATE TARGET (y)
# ------------------------------------------

y = df["label"]


print("\nFeatures (X) shape:")
print(X.shape)

print("\nTarget (y) shape:")
print(y.shape)


# ------------------------------------------
# 3.4 CHECK FOR MISSING VALUES
# ------------------------------------------

print("\nMissing values in features:")
print(X.isnull().sum().sum())


# ------------------------------------------
# 3.5 SPLIT DATA INTO TRAINING AND TESTING
# ------------------------------------------

from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


print("\nTraining data:")
print(X_train.shape)

print("\nTesting data:")
print(X_test.shape)

print("\nTarget distribution in training data:")
print(y_train.value_counts())

print("\nTarget distribution in testing data:")
print(y_test.value_counts())


print("\n" + "=" * 50)
print("STEP 3 COMPLETE!")
print("=" * 50)