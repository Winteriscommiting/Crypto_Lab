import streamlit as st

if "page" not in st.session_state:
    st.session_state.page = "home"

st.title("Cryptography Experiments")

if st.session_state.page == "home":
    if st.button("ex1"):
        st.session_state.page = "cipher_menu"
    if st.button("ex2"):
        st.session_state.page = "playfair"
    if st.button("ex3"):
        st.session_state.page = "prime"

elif st.session_state.page == "cipher_menu":
    st.subheader("Choose Cipher")

    if st.button("Shift Cipher"):
        st.session_state.page = "shift"

    if st.button("Hill Cipher"):
        st.session_state.page = "hill"

elif st.session_state.page == "shift":
    import shift_cipher
    shift_cipher.show()

elif st.session_state.page == "hill":
    import hill_cipher
    hill_cipher.show()

elif st.session_state.page == "playfair":
    import playfair_cipher
    playfair_cipher.show()

elif st.session_state.page == "prime":
    st.subheader("Choose any one")
    
    if st.button("Miller-rabin primality test"):
        st.session_state.page="miller-rabin"
    if st.button("Euclidean Algorithm"):
        st.session_state.page="euclidean"

elif st.session_state.page == "miller-rabin":
    import prime
    prime.show()

elif st.session_state.page == "euclidean":
    import Eucledian
    Eucledian.show()