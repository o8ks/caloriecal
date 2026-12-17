import streamlit as st

st.title("Calorie Tracker")

if "foods" not in st.session_state:
    st.session_state.foods = []

name = st.text_input("Food")
calories = st.number_input("Calories", min_value=0, step=10)

if st.button("Add"):
    if name:
        st.session_state.foods.append((name, calories))

total = 0
for food, cal in st.session_state.foods:
    st.write(f"{food}: {cal} kcal")
    total += cal

st.subheader(f"Total: {total} kcal")

if st.button("Reset"):
    st.session_state.foods = []
    st.rerun()
