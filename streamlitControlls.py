import streamlit as st
import pandas as pd

st.title("Hello, Streamlit!")
st.write("This is a simple Streamlit app.")

#conditional logic with widgets

name = st.text_input("Enter your name:")
if st.button("Submit"):
    st.write(f"Hello, {name}!")


#

upload_file = st.file_uploader("Upload a CSV file", type='csv')
if upload_file:
    df = pd.read_csv(upload_file)
    st.write("Here is the data from the uploaded CSV file:")
    st.dataframe(df)

    st.header("this is a header")
    st.subheader("this is a subheader")
    st.markdown("This is a **markdown** text with *italic* and **bold** formatting.")
    st.code("print('This is a code block')", language='python')

    st.text_input("What is your name?")
    st.text_area("Enter your message:")
    st.number_input("Enter a number", min_value=0, max_value=100, value=50)
    st.slider("Select a value", 0, 100, (25, 75))
    st.selectbox("Choose an option", ["Option 1", "Option 2", "Option 3"])
    st.multiselect("Select multiple options", ["Option A", "Option B", "Option C"])
    st.radio("Select one option", ["Choice 1", "Choice 2", "Choice 3"]) 
    st.checkbox("Check this box")

    option = st.radio("Choose an option", ["Option 1", "Option 2", "Option 3"])
    if option == "Option 1":
        st.write("You selected Option 1.")
    else:
        st.write('you selected Option 2 or Option 3.')

with st.form("my_form"):
    st.write("This is a form. Fill it out and submit.")
    name = st.text_input("Name")
    age = st.number_input("Age", min_value=0, max_value=120)
    submit_button = st.form_submit_button(label="Submit")
    if submit_button:
        st.write(f"Hello, {name}! You are {age} years old.")