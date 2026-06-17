import streamlit as st
import plotly.express as px
import pandas as pd

st.title('Effect of Gaming Dashboard')
st.image('banner1.jpeg')


st.markdown("### Number of Rows and Columns -146 x 21")
st.markdown("### Number of unique games - 18")
st.markdown('### Number of unique city - 47')

col1, col2, col3, col4, col5 = st.columns(5)

col1.subheader('No. of Rows')
col1.markdown('### 146')

col2.subheader('No. of Columns')
col2.markdown('### 21')

col3.subheader('No. of Unique City')
col3.markdown('### 47')

col4.subheader('No. of Unique Games')
col4.markdown('### 18')

col5.subheader('Game causing aggression')
col5.markdown( '### Yes, 64.6% beleives')

df = pd.read_csv('new.csv')

st.dataframe(df)