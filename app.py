import streamlit as st
from ultralytics import YOLO
from PIL import Image, ImageOps

st.title("PCB Defect Detector")

@st.cache_resource
def load():
    return YOLO("best.pt")

file = st.file_uploader("PCB ki photo daalo", type=["jpg", "jpeg", "png"])
if file:
    img = ImageOps.exif_transpose(Image.open(file)).convert("RGB")
    r = load().predict(img, imgsz=1024, conf=0.4)[0]
    st.image(r.plot()[..., ::-1])
    st.write("Defects mile:", len(r.boxes))
