import requests
import streamlit as st

# Uses a free USDA key if you add one in Secrets, otherwise a shared demo key
try:
    API_KEY = st.secrets["USDA_API_KEY"]
except Exception:
    API_KEY = "DEMO_KEY"


def get_calories_per_100g(food):
    url = "https://api.nal.usda.gov/fdc/v1/foods/search"
    params = {
        "query": food,
        "api_key": API_KEY,
        "pageSize": 1,
        "dataType": "Foundation,SR Legacy",
    }
    data = requests.get(url, params=params, timeout=10).json()
    if not data.get("foods"):
        return None, None
    match = data["foods"][0]
    for n in match["foodNutrients"]:
        if n.get("nutrientName", "").startswith("Energy") and n.get("unitName") == "KCAL":
            return match["description"], n["value"]
    return None, None


st.title("Calorie Tracker")

if "foods" not in st.session_state:
    st.session_state.foods = []

food = st.text_input("Food (one item, like banana or white rice)")
grams = st.number_input("Amount in grams", min_value=1, value=100, step=10)

if st.button("Add"):
    if food:
        try:
            name, per_100g = get_calories_per_100g(food)
            if name is None:
                st.error("Couldn't find that food. Try a simpler name.")
            else:
                cal = round(per_100g * grams / 100)
                st.session_state.foods.append((f"{name} ({grams} g)", cal))
        except Exception:
            st.error("Something went wrong. Wait a moment and try again.")

total = 0
for item, cal in st.session_state.foods:
    st.write(f"{item}: about {cal} kcal")
    total += cal

st.subheader(f"Total: about {total} kcal")
st.caption("Data from USDA FoodData Central. Values are estimates.")

if st.button("Reset"):
    st.session_state.foods = []
    st.rerun()
