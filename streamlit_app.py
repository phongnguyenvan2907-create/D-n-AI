import streamlit as st
from ultralytics import YOLO
from PIL import Image
from collections import Counter

st.set_page_config(page_title="AI Vision - Đếm đối tượng", page_icon="🔎", layout="wide")
st.title("🔎 AI Vision – Nhận diện và đếm đối tượng")
st.write("Tải ảnh lên để YOLO nhận diện và thống kê số lượng từng loại đối tượng.")

@st.cache_resource
def load_model():
    # Tương ứng mô hình YOLOv8n pretrained được notebook sử dụng khi chưa có
    # file trọng số riêng trong Google Drive.
    return YOLO("yolov8n.pt")

uploaded = st.file_uploader("Chọn ảnh cần nhận diện", type=["jpg", "jpeg", "png", "webp"])
confidence = st.slider("Ngưỡng độ tin cậy", min_value=0.10, max_value=0.95, value=0.25, step=0.05)

if uploaded is not None:
    image = Image.open(uploaded).convert("RGB")
    st.image(image, caption=f"Ảnh đã tải lên: {uploaded.name}", use_container_width=True)
    if st.button("🔍 Nhận diện đối tượng", type="primary"):
        with st.spinner("Đang tải mô hình và phân tích ảnh..."):
            model = load_model()
            results = model.predict(image, conf=confidence, verbose=False)
            result = results[0]
            annotated = result.plot()[:, :, ::-1]
            names = [model.names[int(cls)] for cls in result.boxes.cls.tolist()] if result.boxes is not None else []
            counts = Counter(names)
        st.subheader("Kết quả nhận diện")
        st.image(annotated, caption="Ảnh sau khi nhận diện", use_container_width=True)
        st.metric("Tổng số đối tượng", len(names))
        if counts:
            st.subheader("Thống kê theo loại")
            st.table([{"Loại đối tượng": name, "Số lượng": count} for name, count in sorted(counts.items())])
        else:
            st.info("Không phát hiện đối tượng nào với ngưỡng độ tin cậy hiện tại.")
