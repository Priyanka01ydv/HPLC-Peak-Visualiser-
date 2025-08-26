import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(page_title="HPLC Peak Visualizer", page_icon="🌸", layout="centered")

# --- Custom CSS for dreamy vibe ---
st.markdown(
    """
    <style>
    body {
        background: linear-gradient(to bottom, #fdfbf9, #e7ebf0);
        color: #2c2c2c;
        font-family: 'Georgia', serif;
    }
    .stButton>button {
        background-color: #d9b8c3;
        color: black;
        border-radius: 12px;
        border: none;
        padding: 0.5em 1em;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background-color: #c9a9b8;
        transform: scale(1.02);
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("HPLC Peak Visualizer 🌸")
st.markdown("Transform retention times into cinematic chromatograms — clean peaks rising like soft melodies.")

# --- User Inputs ---
num_peaks = st.slider("Number of peaks", 1, 6, 3)
run_button = st.button("✨ Generate Chromatogram")

# --- Generate Peaks ---
if run_button:
    x = np.linspace(0, 20, 1000)  # time axis
    y = np.zeros_like(x)

    retention_times = np.linspace(2, 18, num_peaks) + np.random.uniform(-0.5, 0.5, num_peaks)
    widths = np.random.uniform(0.3, 0.8, num_peaks)
    heights = np.random.uniform(0.5, 1.2, num_peaks)

    for rt, w, h in zip(retention_times, widths, heights):
        y += h * np.exp(-0.5 * ((x - rt) / w) ** 2)

    # Add baseline noise
    y += np.random.normal(0, 0.02, size=len(x))

    # Plot chromatogram
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(x, y, color="#a97c9a", linewidth=2)
    ax.set_xlabel("Time (min)")
    ax.set_ylabel("Absorbance (a.u.)")
    ax.set_title("Dreamy Chromatogram 🌙", fontsize=14, fontweight="light")
    ax.spines[['top', 'right']].set_visible(False)
    st.pyplot(fig)

    st.markdown(
        f"""
        **Notes:**  
        - Each Gaussian peak represents a compound at a unique retention time.  
        - Height ~ abundance, width ~ separation quality.  
        - Just like music, some peaks blend, others stand apart — separation as art. 🌸
        """
    )
