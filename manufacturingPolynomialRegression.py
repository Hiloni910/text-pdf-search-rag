
# 1. Import required libraries
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


# 2. Streamlit page settings
st.set_page_config(
    page_title="Polynomial Regression",
    page_icon="📊",
    layout="wide"
)

# Main heading
st.title("📊 Polynomial Regression - Manufacturing Dataset")
st.write("Predict Quality Rating using Polynomial Regression.")

st.divider()


# 3. Load the dataset
df = pd.read_csv("manufacturing.csv")

st.subheader("1. Dataset Preview")

st.write("First 5 rows of the dataset:")
st.dataframe(df.head())

# Display dataset information
col1, col2 = st.columns(2)

with col1:
    st.metric("Total Records", len(df))

with col2:
    st.metric("Total Columns", len(df.columns))


st.divider()


# 4. Select input (X) and output (y)
X = df.drop("Quality Rating", axis=1)
y = df["Quality Rating"]


# 5. Split data into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


# 6. Create Polynomial Regression model
model = make_pipeline(
    PolynomialFeatures(degree=2, include_bias=False),
    StandardScaler(),
    LinearRegression()
)


# 7. Train the model
model.fit(X_train, y_train)


# 8. Make predictions
y_pred = model.predict(X_test)


# 9. Evaluate the model
mae = mean_absolute_error(y_test, y_pred)

mse = mean_squared_error(y_test, y_pred)

rmse = mean_squared_error(y_test, y_pred) ** 0.5

r2 = r2_score(y_test, y_pred)


st.subheader("2. Model Performance")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("MAE", round(mae, 3))

with col2:
    st.metric("MSE", round(mse, 3))

with col3:
    st.metric("RMSE", round(rmse, 3))

with col4:
    st.metric("R² Score", round(r2, 4))


st.divider()


# 10. Actual vs Predicted graph
st.subheader("3. Actual vs Predicted Values")

fig, ax = plt.subplots(figsize=(8, 5))

ax.scatter(y_test, y_pred, alpha=0.5)

ax.set_xlabel("Actual Quality Rating")
ax.set_ylabel("Predicted Quality Rating")

ax.set_title("Polynomial Regression")

# Reference line
ax.plot(
    [y_test.min(), y_test.max()],
    [y_test.min(), y_test.max()],
    "r--"
)

st.pyplot(fig)
plt.close(fig)


st.divider()


# 11. Predict Quality Rating using user input
st.subheader("4. Predict New Quality Rating")

st.write("Enter the manufacturing conditions below:")

temperature = st.number_input(
    "Temperature (°C)",
    min_value=0.0,
    value=220.0
)

pressure = st.number_input(
    "Pressure (kPa)",
    min_value=0.0,
    value=15.0
)

# Derived features must use the same formulas
# as those used to create the original dataset.
st.info(
    "Enter the correct derived feature formulas from your dataset "
    "before using this prediction section."
)

# Predict button
if st.button("Predict Quality Rating"):

    st.warning(
        "The three derived feature formulas have not yet been verified. "
        "Use the original dataset formulas before making a prediction."
    )
