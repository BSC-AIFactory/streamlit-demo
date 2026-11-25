
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# --------------------------------
# Application configuration
# --------------------------------

st.set_page_config(
    page_title="Data Analysis Demo",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Interactive Data Analysis")
st.write("Welcome to this Streamlit demonstration!")

# --------------------------------
# Generate sample dataset
# --------------------------------

@st.cache_data
def generate_data():
    np.random.seed(42)

    data = pd.DataFrame({
        "Age": np.random.randint(18, 65, 150),
        "Income": np.random.normal(30000, 8000, 150),
        "Group": np.random.choice(["A", "B", "C"], 150),
        "Satisfaction": np.random.randint(1, 11, 150)
    })

    return data

df = generate_data()

# --------------------------------
# Sidebar: interactive filters
# --------------------------------

st.sidebar.header("Filters")

selected_groups = st.sidebar.multiselect(
    "Select groups",
    options=df["Group"].unique(),
    default=df["Group"].unique()
)

filtered_data = df[
    df["Group"].isin(selected_groups)
]

# --------------------------------
# Display key performance indicators
# --------------------------------

col1, col2, col3 = st.columns(3)

col1.metric(
    "Number of observations",
    len(filtered_data)
)

col2.metric(
    "Average age",
    round(filtered_data["Age"].mean(), 1)
)

col3.metric(
    "Average income",
    f"€{filtered_data['Income'].mean():,.0f}"
)

st.divider()

# --------------------------------
# Scatter plot with groups
# --------------------------------

st.subheader("Scatter plot with groups")

fig = px.scatter(
    filtered_data,
    x="Age",
    y="Income",
    color="Group",
    size="Satisfaction",
    hover_data=["Satisfaction"],
    title="Age vs Income"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# --------------------------------
# Data distributions
# --------------------------------

col1, col2 = st.columns(2)

with col1:
    st.subheader("Age distribution")

    fig = px.histogram(
        filtered_data,
        x="Age",
        color="Group",
        barmode="overlay"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with col2:
    st.subheader("Satisfaction by group")

    fig = px.box(
        filtered_data,
        x="Group",
        y="Satisfaction",
        color="Group"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# --------------------------------
# Display dataset
# --------------------------------

st.subheader("Dataset")

st.dataframe(
    filtered_data,
    use_container_width=True
)

# --------------------------------
# Download filtered dataset
# --------------------------------

csv_data = filtered_data.to_csv(index=False)

st.download_button(
    label="Download filtered dataset",
    data=csv_data,
    file_name="dataset.csv",
    mime="text/csv"
)

st.success("Demo completed successfully!")

