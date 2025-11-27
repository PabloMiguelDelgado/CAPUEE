import streamlit as st
import pandas as pd


df_price = pd.DataFrame({
    'Name' : ['aaaa', 'bbbb', 'cccc', 'dddd'],
    'Number' : [1, 2, 3, 4],
})
st.title('First Dashboard')
st.write('The 1st dashboard')
st.dataframe(df_price.iloc[:3])

name = st.text_input('Name')
if name and len(name) > 2:
    st.write(name[:-2])

tab1, tab2, tab3 = st.tabs(['Overview', 'Details', 'Settings'])
with tab1:
    st.write('Overview content')
with tab2:
    st.write('Details content')
with tab3:
    st.write('Settings content')
col1, col2, col3 = st.columns(3)
with col1:
    st.metric('Temperature', '25C', '1.2C')
with col2:
    st.metric('Pressure', '101 kPa', '-0.5 kPa')