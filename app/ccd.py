import  streamlit as st
import pandas as pd
st.title("Customer Churn Prediction")
st.subheader("This is a simple web application to predict customer churn based on their complaints and satisfaction score.")
file=st.file_uploader("Upload your customer data CSV file", type=["csv","xlsx"])
if file:
    df=pd.read_csv(file)
    c1, c2=st.columns(2)
    with c1:
        st.write("Duplicated Data")
        st.write(df['Customer_ID'].duplicated().sum())
        remove_duplicates=st.selectbox("Tick if you want to remove duplicates:",["","Yes","No"])
        if remove_duplicates:
            df.drop_duplicates(subset=['Customer_ID'],  inplace=True)
            st.success("Duplicates removed successfully!")
        else:
            st.warning("Duplicates not removed.")
    with c2:
        st.write("Missing Data")
        st.write(df.isna().sum())
        selection=st.multiselect("Select columns to fill missing values:", df.columns[df.isna().sum() > 0])
        if selection:
            for col in selection:
                df[col]=df[col].fillna(df[col].mean())
            st.success("Missing values filled with mean successfully!")
        else:
            st.warning("Missing values not filled.")
    st.success("Data Preprocessing Completed")
    st.write(df)
    st.write(df[df["Churn"] == "Yes"]["Customer_ID"])
