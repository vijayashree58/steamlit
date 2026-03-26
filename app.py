import streamlit as st
st.title("Form")
first_name = st.text_input("First Name")
last_name = st.text_input("Last Name")
email = st.text_input("Email")
if st.button("Submit"):
    st.write("Mail Format:")
    st.write("Dear", first_name, last_name)
    st.write("Your registration is successful.")
    st.write("Email:", email)
    st.write("Thank you")