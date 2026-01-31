# -*- coding: utf-8 -*-
"""
Created on Sat Jan 31 22:55:01 2026

@author: lmang
"""

import streamlit as st
from PIL import Image

# ------------------ Page Config ------------------
st.set_page_config(
    page_title="Researcher Profile | CSS 2026",
    page_icon="🧑🏽‍🔬",
    layout="wide"
)

# ------------------ Custom CSS ------------------
st.markdown("""
<style>
@keyframes fadeIn {
    from {opacity: 0;}
    to {opacity: 1;}
}

.main {
    animation: fadeIn 1.2s ease-in;
}

.card {
    background-color: #0f172a;
    padding: 1.5rem;
    border-radius: 18px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.25);
    transition: transform 0.3s ease;
}

.card:hover {
    transform: translateY(-6px);
}

h1, h2, h3 {
    color: #38bdf8;
}

p, li {
    font-size: 16px;
}
</style>
""", unsafe_allow_html=True)

# ------------------ Sidebar ------------------
st.sidebar.title("📍 Navigation")
section = st.sidebar.radio(
    "Explore",
    ["Profile", "Research", "Projects", "Skills", "Contact"]
)

st.sidebar.markdown("---")
st.sidebar.caption("CSS 2026 • Streamlit Cloud")

# ------------------ Header ------------------
col1, col2 = st.columns([1, 3])

with col1:
    image = Image.open("profile.jpg")
    st.image(image, use_column_width=True)

with col2:
    st.title("Bonginkosi Sibeko")
    st.subheader("🧪 BSc Student | Data Science | Physical Sciences")
    st.write(
        "Building data-driven solutions and exploring science through computation."
    )

st.markdown("---")

# ------------------ Profile ------------------
if section == "Profile":
    st.header("👤 About Me")

    st.markdown(
        """
        <div class="card">
        <p>
        I am a BSc Honours (Mathematics) student at Sefako Makgatho Health Sciences University passionate about <b>data science, physics,
        mathematics, and scientific research</b>.  
        I enjoy turning raw data into meaningful insights and building tools that
        support scientific discovery.
        In my free time, I love to spend time in the garden or experimenting in the kitchen.
        </p>
        </div>
        """,
        unsafe_allow_html=True
    )

# ------------------ Research ------------------
elif section == "Research":
    st.header("🧠 Research Interests")

    st.markdown(
        """
        <div class="card">
        <ul>
            <li>Data Science & Analytics</li>
            <li>Scientific Computing</li>
            <li>Physics Experiments & Simulations</li>
            <li>Chemistry Data Analysis</li>
            <li>Machine Learning in Science</li>
        </ul>
        </div>
        """,
        unsafe_allow_html=True
    )

# ------------------ Projects ------------------
elif section == "Projects":
    st.header("🛠️ Projects & Work")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(
            """
            <div class="card">
            <h3>📊 Data Projects</h3>
            <ul>
                <li>Weather vs Rentals Analysis</li>
                <li>Data Cleaning Pipelines</li>
                <li>Exploratory Data Analysis</li>
            </ul>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            """
            <div class="card">
            <h3>🧪 Laboratory Work</h3>
            <ul>
                <li>Atomic Spectra Analysis</li>
                <li>Thermodynamics of Ice</li>
                <li>Error & Uncertainty Analysis</li>
            </ul>
            </div>
            """,
            unsafe_allow_html=True
        )

# ------------------ Skills ------------------
elif section == "Skills":
    st.header("⚙️ Skills")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            """
            <div class="card">
            <h3>💻 Programming</h3>
            <ul>
                <li>Python</li>
                <li>Pandas</li>
                <li>NumPy</li>
                <li>Streamlit</li>
            </ul>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            """
            <div class="card">
            <h3>📈 Data</h3>
            <ul>
                <li>Data Cleaning</li>
                <li>Visualization</li>
                <li>Statistics</li>
            </ul>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            """
            <div class="card">
            <h3>🔬 Science</h3>
            <ul>
                <li>Experimental Design</li>
                <li>Scientific Writing</li>
                <li>Error Analysis</li>
            </ul>
            </div>
            """,
            unsafe_allow_html=True
        )

# ------------------ Contact ------------------
elif section == "Contact":
    st.header("📬 Contact")

    st.markdown(
        """
        <div class="card">
        <p><b>Email:</b> yourname@example.com</p>
        <p><b>GitHub:</b> https://github.com/yourusername</p>
        <p><b>LinkedIn:</b> https://linkedin.com/in/yourusername</p>
        </div>
        """,
        unsafe_allow_html=True
    )

# ------------------ Footer ------------------
st.markdown("---")
st.caption("© 2026 • CSS Modern Streamlit Research Profile")
