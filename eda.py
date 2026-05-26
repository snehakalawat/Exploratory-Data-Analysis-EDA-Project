import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv('dataset.csv')

# First rows
print(df.head())

# Dataset info
print(df.info())

# Statistical summary
print(df.describe())

# Missing values
print(df.isnull().sum())

# -----------------------------
# Heatmap
# -----------------------------

plt.figure(figsize=(8,6))

sns.heatmap(
    df.corr(numeric_only=True),
    annot=True,
    cmap='coolwarm'
)

plt.title('Correlation Heatmap')

plt.show()

# -----------------------------
# Histograms
# -----------------------------

df[['math score', 'reading score', 'writing score']].hist(
    figsize=(10,6)
)

plt.suptitle('Score Distributions')

plt.show()

# -----------------------------
# Gender Distribution
# -----------------------------

plt.figure(figsize=(6,4))

sns.countplot(
    x='gender',
    data=df
)

plt.title('Gender Distribution')

plt.show()

# -----------------------------
# Scatter Plot
# -----------------------------

plt.figure(figsize=(7,5))

sns.scatterplot(
    x='math score',
    y='reading score',
    hue='gender',
    data=df
)

plt.title('Math Score vs Reading Score')

plt.show()

# -----------------------------
# Boxplot
# -----------------------------

plt.figure(figsize=(8,5))

sns.boxplot(
    data=df[['math score', 'reading score', 'writing score']]
)

plt.title('Score Boxplot')

plt.show()