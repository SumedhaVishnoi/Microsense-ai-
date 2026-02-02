import streamlit as st
import numpy as np
from PIL import Image
from inference.detector import detect_and_count

st.set_page_config(page_title="MICROSCOPE AI")

st.title("🔬 MICROSCOPE AI")
st.write("Upload microscopic image to count larvae")

uploaded = st.file_uploader("Upload Image", type=["jpg","jpeg","png"])

if uploaded:
    image = Image.open(uploaded)
    st.image(image, caption="Uploaded Image", use_column_width=True)

    img_np = np.array(image)

    with st.spinner("Analyzing image..."):
        count, output_img = detect_and_count(img_np)

    st.image(output_img, caption="Detected Objects", use_column_width=True)
    st.success(f"Estimated Larvae Count: {count}")

