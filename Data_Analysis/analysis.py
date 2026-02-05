import pandas as pd
import matplotlib.pyplot as plt

# -------------------- Load Dataset --------------------
df = pd.read_csv("Data_Analysis/data.csv")

print("Dataset Shape:", df.shape)
print("\nFirst 5 Rows:\n", df.head())

# -------------------- Separate Numerical Data --------------------
numeric_df = df.select_dtypes(include='number')

print("\nNumerical Columns Summary:\n")
print(numeric_df.describe())

# -------------------- Visualization 1: Bar Chart --------------------
numeric_df.mean().plot(kind='bar')
plt.title("Average Scores by Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Score")
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig("Data_Analysis/plots/average_scores.png")
plt.clf()

# -------------------- Visualization 2: Improved Scatter Plot --------------------
correlation = df["math score"].corr(df["reading score"])

plt.scatter(
    df["math score"],
    df["reading score"],
    alpha=0.6,
    s=30
)

plt.xlabel("Math Score")
plt.ylabel("Reading Score")
plt.title(f"Math Score vs Reading Score (Correlation = {correlation:.2f})")
plt.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig("Data_Analysis/plots/math_vs_reading.png")
plt.clf()

# -------------------- Visualization 3: Correlation Heatmap --------------------
corr_matrix = numeric_df.corr()

plt.imshow(corr_matrix)
plt.colorbar()
plt.xticks(range(len(corr_matrix)), corr_matrix.columns, rotation=45)
plt.yticks(range(len(corr_matrix)), corr_matrix.columns)
plt.title("Correlation Heatmap of Scores")
plt.tight_layout()
plt.savefig("Data_Analysis/plots/correlation_heatmap.png")
plt.clf()

print("\n✅ Data analysis completed successfully.")
print("📊 All plots saved in Data_Analysis/plots/")
