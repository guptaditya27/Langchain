import streamlit as st
import pandas as pd
import numpy as np


# title of the app
st.title("Hello Streamlit")
st.write("This is simple text")

# create a simple dataframe
df=pd.DataFrame({
    'first_column':[1,2,3,4],
    'second_column':[10,20,30,40]
})
#displaying dataframe
st.write("Here is the DAta Frame")
st.write(df)

#creating line chart
chart_data=pd.DataFrame(
    np.random.randn(20,3),columns=['a','b','c']
)
st.line_chart(chart_data)