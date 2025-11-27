import streamlit as st
import pandas as pd
from cleaner import DataCleaner

st.title("🧹 AI Data Cleaner & Organizer")

uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.subheader("Original Data")
    st.dataframe(df)

    cleaner = DataCleaner()

    if st.button("Clean Data"):
        cleaned_df = cleaner.clean_all(df)

        st.subheader("Cleaned Data")
        st.dataframe(cleaned_df)

        # Download link
        cleaned_csv = cleaned_df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="Download Cleaned CSV",
            data=cleaned_csv,
            file_name="cleaned_data.csv",
            mime="text/csv"
        )
