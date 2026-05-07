import streamlit as st

cities_in_ghana = [
    "Accra",
    "Kumasi",
    "Tamale",
    "Takoradi",
    "Ashaiman",
    "Tema",
    "Cape Coast",
    "Obuasi",
    "Sunyani",
    "Sekondi-Takoradi",
]


st.title("User Registration")

if st.session_state.get("register_button", False):
    st.success("You have successfully registered.")


first_name = st.text_input(
    label="First name",
    placeholder="Enter your first name",
)

last_name = st.text_input(
    label="Last name",
    placeholder="Enter your last name",
)

email = st.text_input(
    label="Email",
    placeholder="Enter your email",
)

city = st.selectbox(
    label="City",
    options=cities_in_ghana,
    placeholder="Select your city",
)

button = st.button(
    label="Register",
    key="register_button",
)
