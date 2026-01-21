import streamlit as st
import os


st.set_page_config(page_title="Project", layout="wide")


st.title("KUY ISUS ")
st.write("อย่าดึงฟ้าลงตํ่า")

st.divider()

st.header("📸 Picture of รั่ว ")

base_path = os.path.dirname(__file__)

image_files = ["ko.jpg", "millo.jpg"]

cols = st.columns(2)

for index, img_name in enumerate(image_files):
    img_Path = os.path.join(base_path, img_name) 
    if os.path.exists(img_Path):
        with cols[index % 2]:
          st.image(img_Path, caption=f"Work: {img_name}", use_container_width=True)
    else:
        with cols[index % 2]:
            st.warning(f"⚠️ File '{img_name}' not found here")


st.divider()