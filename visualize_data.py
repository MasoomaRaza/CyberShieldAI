import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# CYBERSHIELD AI
# EXPLORATORY DATA ANALYSIS
# ==========================================

print("=" * 50)
print("       CYBERSHIELD AI - DATA ANALYSIS")
print("=" * 50)

# Load dataset
df = pd.read_csv("dataset/phishing.csv")

print(f"\nTotal URLs: {len(df):,}")
print(f"Total Features: {df.shape[1] - 1}")


# ==========================================
# LABEL INFORMATION
# ==========================================

phishing_count = (df["label"] == 0).sum()
legitimate_count = (df["label"] == 1).sum()

total = len(df)

phishing_percentage = phishing_count / total * 100
legitimate_percentage = legitimate_count / total * 100

print("\nClassification:")
print(f"Phishing URLs:    {phishing_count:,} ({phishing_percentage:.2f}%)")
print(f"Legitimate URLs:  {legitimate_count:,} ({legitimate_percentage:.2f}%)")


# ==========================================
# CHART 1
# PHISHING VS LEGITIMATE
# ==========================================

labels = ["Phishing", "Legitimate"]
values = [phishing_count, legitimate_count]

fig, ax = plt.subplots(figsize=(10, 6))

bars = ax.bar(labels, values, width=0.55)

ax.set_title(
    "CyberShield AI — URL Classification",
    fontsize=20,
    fontweight="bold",
    pad=20
)

ax.set_ylabel("Number of URLs", fontsize=12)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

ax.grid(
    axis="y",
    linestyle="--",
    alpha=0.25
)

ax.set_axisbelow(True)

for bar, value in zip(bars, values):
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height(),
        f"{value:,}",
        ha="center",
        va="bottom",
        fontsize=12,
        fontweight="bold"
    )

plt.tight_layout()

plt.savefig(
    "classification_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# ==========================================
# CHART 2
# URL LENGTH DISTRIBUTION
# ==========================================

fig, ax = plt.subplots(figsize=(10, 6))

phishing_lengths = df[df["label"] == 0]["URLLength"]
legitimate_lengths = df[df["label"] == 1]["URLLength"]

ax.hist(
    phishing_lengths,
    bins=50,
    alpha=0.6,
    label="Phishing"
)

ax.hist(
    legitimate_lengths,
    bins=50,
    alpha=0.6,
    label="Legitimate"
)

ax.set_title(
    "URL Length Distribution",
    fontsize=20,
    fontweight="bold",
    pad=20
)

ax.set_xlabel("URL Length", fontsize=12)
ax.set_ylabel("Frequency", fontsize=12)

ax.legend()

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

ax.grid(
    axis="y",
    linestyle="--",
    alpha=0.2
)

plt.tight_layout()

plt.savefig(
    "url_length_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# ==========================================
# CHART 3
# HTTPS USAGE
# ==========================================

https_data = pd.crosstab(
    df["IsHTTPS"],
    df["label"]
)

fig, ax = plt.subplots(figsize=(10, 6))

https_data.plot(
    kind="bar",
    ax=ax
)

ax.set_title(
    "HTTPS Usage by URL Classification",
    fontsize=20,
    fontweight="bold",
    pad=20
)

ax.set_xlabel("HTTPS Status", fontsize=12)
ax.set_ylabel("Number of URLs", fontsize=12)

ax.set_xticklabels(
    ["No HTTPS", "HTTPS"],
    rotation=0
)

ax.legend(
    ["Phishing", "Legitimate"],
    title="Classification"
)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

ax.grid(
    axis="y",
    linestyle="--",
    alpha=0.2
)

plt.tight_layout()

plt.savefig(
    "https_usage.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


# ==========================================
# CHART 4
# SUBDOMAIN ANALYSIS
# ==========================================

fig, ax = plt.subplots(figsize=(10, 6))

phishing_subdomains = df[df["label"] == 0]["NoOfSubDomain"]
legitimate_subdomains = df[df["label"] == 1]["NoOfSubDomain"]

ax.hist(
    phishing_subdomains,
    bins=15,
    alpha=0.6,
    label="Phishing"
)

ax.hist(
    legitimate_subdomains,
    bins=15,
    alpha=0.6,
    label="Legitimate"
)

ax.set_title(
    "Number of Subdomains",
    fontsize=20,
    fontweight="bold",
    pad=20
)

ax.set_xlabel("Number of Subdomains", fontsize=12)
ax.set_ylabel("Frequency", fontsize=12)

ax.legend()

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

ax.grid(
    axis="y",
    linestyle="--",
    alpha=0.2
)

plt.tight_layout()

plt.savefig(
    "subdomain_analysis.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()


print("\n" + "=" * 50)
print("Visualization complete!")
print("Charts saved as PNG files.")
print("=" * 50)