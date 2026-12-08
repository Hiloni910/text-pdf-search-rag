
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

# Load dataset
data = pd.read_csv("Mall_Customers.csv")

# Title
st.title("🛍️ Mall Customer Analysis")

# Display dataset
st.header("Customer Dataset")
st.dataframe(data)

# Basic information
st.header("Dataset Information")

st.write("Total Customers:", len(data))
st.write("Average Age:", np.mean(data["Age"]))
st.write("Average Income:", np.mean(data["Annual Income (k$)"]))
st.write("Average Spending Score:", np.mean(data["Spending Score (1-100)"]))

# Statistical summary
st.subheader("Statistical Summary")
st.write(data.describe())


# 1. Gender Distribution
st.header("1. Genre Distribution")

fig, ax = plt.subplots()
data["Genre"].value_counts().plot.pie(
    autopct="%1.1f%%", ax=ax
)
st.pyplot(fig)
plt.close(fig)


# 2. Age Distribution
st.header("2. Age Distribution")

fig, ax = plt.subplots()
sns.histplot(data["Age"], bins=15, kde=True, ax=ax)
ax.set_xlabel("Age")
ax.set_ylabel("Number of Customers")
st.pyplot(fig)
plt.close(fig)


# 3. Annual Income
st.header("3. Annual Income Distribution")

fig, ax = plt.subplots()
sns.histplot(data["Annual Income (k$)"], bins=15, kde=True, ax=ax)
ax.set_xlabel("Annual Income")
st.pyplot(fig)
plt.close(fig)


# 4. Spending Score
st.header("4. Spending Score Distribution")

fig, ax = plt.subplots()
sns.histplot(data["Spending Score (1-100)"], bins=15, kde=True, ax=ax)
ax.set_xlabel("Spending Score")
st.pyplot(fig)
plt.close(fig)


# 5. Income vs Spending Score
st.header("5. Income vs Spending Score")

fig, ax = plt.subplots()
sns.scatterplot(
    data=data,
    x="Annual Income (k$)",
    y="Spending Score (1-100)",
    hue="Genre",
    ax=ax
)
st.pyplot(fig)
plt.close(fig)


# 6. Age vs Spending Score
st.header("6. Age vs Spending Score")

fig, ax = plt.subplots()
sns.scatterplot(
    data=data,
    x="Age",
    y="Spending Score (1-100)",
    hue="Genre",
    ax=ax
)
st.pyplot(fig)
plt.close(fig)


# 7. Correlation Heatmap
st.header("7. Correlation Heatmap")

fig, ax = plt.subplots()
sns.heatmap(
    data[["Age", "Annual Income (k$)", "Spending Score (1-100)"]].corr(),
    annot=True,
    cmap="coolwarm",
    ax=ax
)
st.pyplot(fig)
plt.close(fig)

st.success("Analysis Completed Successfully!")
