import streamlit as st
import random

def power(base, exponent, modulus):
    result = 1
    base = base % modulus
    while exponent > 0:
        if exponent % 2 == 1:
            result = (result * base) % modulus
        exponent = exponent >> 1
        base = (base * base) % modulus
    return result

def miller_rabin(n, k=5):
    if n <= 1: return False
    if n <= 3: return True
    if n % 2 == 0: return False

    r, d = 0, n - 1
    while d % 2 == 0:
        r += 1
        d //= 2

    for _ in range(k):
        a = random.randint(2, n - 2)
        x = power(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(r - 1):
            x = power(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True

def fermat_test(n, k=5):
    if n <= 1: return False
    if n <= 3: return True
    if n % 2 == 0: return False

    for _ in range(k):
        a = random.randint(2, n - 2)
        if power(a, n - 1, n) != 1:
            return False
    return True

def show():
    st.title("Miller-Rabin Primality Test")

    st.write("Enter a number to check if it's prime.")

    number_input = st.number_input("Enter a number", min_value=0, step=1, format="%d")

    if st.button("Check Primality (Miller-Rabin)"):
        if miller_rabin(int(number_input)):
            st.success(f"{int(number_input)} is probably prime (Miller-Rabin).")
        else:
            st.error(f"{int(number_input)} is composite (Miller-Rabin).")

    if st.button("Check Primality (Fermat)"):
        if fermat_test(int(number_input)):
            st.success(f"{int(number_input)} is probably prime (Fermat).")
        else:
            st.error(f"{int(number_input)} is composite (Fermat).")

    if st.button("Back"):
        st.session_state.page = "home"
