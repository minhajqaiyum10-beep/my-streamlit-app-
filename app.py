import streamlit as st
st.title("My First streamlit App")
st.write("Hello, this is working!")

st.title("This is my Header")

st.text("This is plain text.")
st.markdown("### This is a markdown header")

st.markdown("* Initial Assessment: A Healthy BMI")

if st.button('Press Now'):
    st.write('Hello Minhaj!')

if st.checkbox('Show text'):
    st.write('This text is visible')

choice = st.radio("Pick one:", ["A", "B", "C"])
st.write(f"You picked {choice}")

option = st.selectbox("Choose an option", ["X", "Y", "Z"])
st.write(f"Option: {option}")

level = st.slider("Select a value", 1, 100)
st.write(f"Selected: {level}")

name = st.text_input("What's your name?")
st.write(f"Hello, {name}!")

age = st.number_input("What’s your age?")
st.write(f"Your age is: {age}")