import streamlit as st

st.title("Streamlit Test")
st.write("Hello World!")

print("This file is running")
import streamlit as st
import pandas as pd
import time
st.set_page_config(
    page_title="AI Dashboard",
    page_icon=":",
    layout="wide",
    initial_sidebar_state="expanded"
)
st.markdown("""
<style>
.main {
    background-color: #f5f7fa;
}

.stButton>button {
    background-color: #4CAF50;
    color: white;
    border-radius: 10px;
    height: 45px;
    width: 100%;
    font-size:18px;
}

.stButton>button:hover {
    background-color: #45a049;
}

.card {
    background-color:white;
    padding:20px;
    border-radius:15px;
    box-shadow:0px 3px 10px rgba(0,0,0,0.15);
    text-align:center;
}

.big-font{
    font-size:40px;
    font-weight:bold;
    color:#1E88E5;
}

.small-font{
    font-size:18px;
    color:gray;
}
</style>
""", unsafe_allow_html=True)
st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Choose Page",
    ["Home", " Dashboard", "Analytics", "ℹ️ About"]
)

st.sidebar.markdown("---")
st.sidebar.success("Streamlit Advanced UI")
if page == "Home":

    st.markdown(
        "<p class='big-font'> Welcome to AI Dashboard</p>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p class='small-font'>Modern Streamlit Frontend Example</p>",
        unsafe_allow_html=True
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Users", "2,350", "+25")

    with col2:
        st.metric("Revenue", "$18,500", "+15%")

    with col3:
        st.metric("Projects", "58", "+8")

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="card">
        <h3>Machine Learning</h3>
        <p>Predict using AI models.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
        <h3>Data Analytics</h3>
        <p>Visualize your datasets.</p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    name = st.text_input("Enter Your Name")

    age = st.slider(
        "Select Age",
        18,
        60,
        25
    )

    option = st.selectbox(
        "Choose Department",
        ["AI", "Data Science", "Python", "Cloud"]
    )

    if st.button("Submit"):

        with st.spinner("Processing..."):
            time.sleep(2)

        st.success("Submitted Successfully!")

        st.write("### User Information")

        st.write(f"**Name:** {name}")
        st.write(f"**Age:** {age}")
        st.write(f"**Department:** {option}")
elif page == " Dashboard":

    st.title("Dashboard")

    data = pd.DataFrame({
        "Month":["Jan","Feb","Mar","Apr","May","Jun"],
        "Sales":[120,150,180,160,200,250]
    })

    st.line_chart(data.set_index("Month"))

    st.bar_chart(data.set_index("Month"))
elif page == "Analytics":

    st.title("Analytics")

    progress = st.progress(0)

    for i in range(100):
        time.sleep(0.02)
        progress.progress(i+1)

    st.success("Analysis Completed!")
else:

    st.title("ℹAbout")

    st.info("""
    This is an advanced Streamlit UI template.

    Features:
    ✔ Modern Layout
    ✔ Sidebar Navigation
    ✔ Metrics
    ✔ Cards
    ✔ Charts
    ✔ Progress Bar
    ✔ Responsive Design
    ✔ Custom CSS
    """)