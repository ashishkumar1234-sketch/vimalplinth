import streamlit as st
import math

# Page config
st.set_page_config(
    page_title="Plinth Area Calculator",
    page_icon="🏠",
    layout="centered"
)

# Custom CSS (modern UI)
st.markdown("""
<style>
.main {
    background-color: #0f172a;
}
h1 {
    text-align: center;
    color: #f8fafc;
}
.card {
    background-color: #1e293b;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 4px 20px rgba(0,0,0,0.3);
    margin-bottom: 20px;
}
.result {
    font-size: 22px;
    font-weight: bold;
    color: #38bdf8;
}
.sidebar .sidebar-content {
    background-color: #020617;
}
</style>
""", unsafe_allow_html=True)

# Title
st.title("🏠 Plinth Area Calculator")

# Sidebar
st.sidebar.title("Created by Vimal Kumar")
st.sidebar.markdown("## 📌 Instructions")
st.sidebar.info(
    "1. Select a shape\n"
    "2. Enter dimensions\n"
    "3. Click Add Area\n"
    "4. Click Finish for total\n"
    "5. All dimensions in feet"
)

st.sidebar.markdown("## 📖 What is Plinth Area?")
st.sidebar.write(
    "Total covered built-up area at floor level including walls."
)

# Session state
if "areas" not in st.session_state:
    st.session_state.areas = []

# Shape selection (card)
st.markdown('<div class="card">', unsafe_allow_html=True)

shape = st.selectbox("📐 Select Shape", ["Rectangle", "Square", "Circle"])

area = 0

if shape == "Rectangle":
    col1, col2 = st.columns(2)
    with col1:
        length = st.number_input("Length (ft)", min_value=0.0,step=.5)
    with col2:
        breadth = st.number_input("Breadth (ft)", min_value=0.0,step=.5)
    area = length * breadth

elif shape == "Square":
    side = st.number_input("Side (ft)", min_value=0.0,step=.5)
    area = side * side

elif shape == "Circle":
    radius = st.number_input("Radius (ft)", min_value=0.0,step=.5)
    area = math.pi * radius * radius

st.markdown('</div>', unsafe_allow_html=True)

# Result card
st.markdown('<div class="card">', unsafe_allow_html=True)
st.markdown(f'<p class="result">Calculated Area: {area:.2f} sq ft</p>', unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# Buttons
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("➕ Add"):
        st.session_state.areas.append(area)
        st.toast("Area Added ✅")

with col2:
    if st.button("✅ Finish"):
        total = sum(st.session_state.areas)
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("🏁 Total Plinth Area")
        st.success(f"{total:.2f} sq ft")
        st.markdown('</div>', unsafe_allow_html=True)

with col3:
    if st.button("🗑 Clear"):
        st.session_state.areas = []
        st.warning("Cleared!")

# Added areas
if st.session_state.areas:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("📊 Added Areas")

    for i, a in enumerate(st.session_state.areas, 1):
        st.write(f"🔹 Area {i}: {a:.2f} sq ft")

    st.markdown('</div>', unsafe_allow_html=True)