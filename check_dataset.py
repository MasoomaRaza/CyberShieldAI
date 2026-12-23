import pandas as pd

# ==========================================
# CYBERSHIELD AI
# DATASET VALIDATION
# ==========================================

print("=" * 50)
print("       CYBERSHIELD AI - DATASET CHECK")
print("=" * 50)


# ==========================================
# STEP 1: LOAD DATASET
# ==========================================

print("\nLoading dataset...")

df = pd.read_csv("dataset/phishing.csv")

print(f"Total rows: {len(df):,}")


# ==========================================
# STEP 2: CHECK DUPLICATE URLs
# ==========================================

duplicate_urls = df["URL"].duplicated().sum()

print("\nDuplicate URLs:")
print(f"{duplicate_urls:,}")


# ==========================================
# STEP 3: CHECK DUPLICATE ROWS
# ==========================================

duplicate_rows = df.duplicated().sum()

print("\nDuplicate complete rows:")
print(f"{duplicate_rows:,}")


# ==========================================
# STEP 4: CHECK WHETHER DUPLICATE URLs
# HAVE DIFFERENT LABELS
# ==========================================

url_label_counts = df.groupby("URL")["label"].nunique()

conflicting_urls = (url_label_counts > 1).sum()

print("\nURLs with conflicting labels:")
print(f"{conflicting_urls:,}")


# ==========================================
# STEP 5: LABEL DISTRIBUTION
# ==========================================

print("\nLabel distribution:")

print(df["label"].value_counts())


print("\n" + "=" * 50)
print("DATASET CHECK COMPLETE!")
print("=" * 50)