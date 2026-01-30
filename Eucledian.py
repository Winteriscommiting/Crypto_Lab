import streamlit as st
def euclidean(a,b):
    if b==0:
        return a
    else:
        return euclidean(b,a%b)

def show():
    st.title("Euclidean Algorithm for GCD")
    a = abs(st.number_input("Enter first number",min_value=0, step=1, format="%d"))
    b = abs(st.number_input("Enter second number",min_value=0, step=1, format="%d"))
    
    if st.button("Get GCD"):
        if euclidean(a,b):
            res=euclidean(a,b)
            st.success(f"GCD of {int(a)} and {int(b)} is {res}")
        else:
            st.error("Error finding GCD")
            
    if st.button("Back"):
        st.session_state.page = "home"