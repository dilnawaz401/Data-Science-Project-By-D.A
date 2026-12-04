from pathlib import Path

import cv2
import numpy as np
import streamlit as st
from skimage.metrics import structural_similarity


REFERENCE_IMAGE = (
    Path(__file__).parent.parent
    / "Code"
    / "pan_card_tampering"
    / "image"
    / "orginal.jpeg"
)
IMAGE_SIZE = (250, 160)


st.set_page_config(
    page_title="PAN Card Tampering Check",
    page_icon="🔎",
    layout="wide",
)
st.markdown(
    """
    <style>
    [data-testid="stAppViewContainer"] {
        background: linear-gradient(180deg, #f3f6ff 0%, #fbfcff 360px, #ffffff 100%);
    }
    [data-testid="stMainBlockContainer"] {
        max-width: 1400px;
        padding-top: 0.35rem !important;
        padding-bottom: 0.35rem !important;
    }
    [data-testid="stHeader"] {
        background: transparent;
    }
    .hero {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 0.75rem;
        padding: 0.45rem 0.8rem;
        margin-bottom: 0.35rem;
        border-radius: 14px;
        color: #ffffff;
        background: linear-gradient(125deg, #243b80, #536fe2);
        box-shadow: 0 8px 20px rgba(49, 73, 155, 0.14);
    }
    .hero-title {
        min-width: 0;
    }
    .hero-kicker {
        margin: 0 !important;
        color: #d7e1ff;
        font-size: 0.58rem !important;
        font-weight: 700;
        letter-spacing: 0.13em;
        text-transform: uppercase;
        line-height: 1.1 !important;
    }
    .hero h1 {
        margin: 0 !important;
        padding: 0 !important;
        color: #ffffff;
        font-size: 1.35rem !important;
        line-height: 1.1 !important;
    }
    .credit {
        display: inline-block;
        flex-shrink: 0;
        padding: 0.2rem 0.55rem;
        border: 1px solid rgba(255, 255, 255, 0.3);
        border-radius: 999px;
        color: #ffffff;
        background: rgba(255, 255, 255, 0.12);
        font-size: 0.7rem;
    }
    div[data-testid="stMetric"] {
        padding: 0.25rem 0.5rem;
        border: 1px solid #e7ebf5;
        border-radius: 16px;
        background: #ffffff;
        box-shadow: 0 5px 18px rgba(30, 48, 100, 0.06);
        color: #172554 !important;
    }
    div[data-testid="stMetric"] [data-testid="stMetricLabel"],
    div[data-testid="stMetric"] [data-testid="stMetricValue"],
    div[data-testid="stMetric"] [data-testid="stMetricValue"] * {
        color: #172554 !important;
    }
    label[data-testid="stWidgetLabel"] {
        color: #243b80 !important;
        font-weight: 600 !important;
    }
    section[data-testid="stFileUploaderDropzone"] {
        border: 1px dashed #9aa9db !important;
        border-radius: 14px;
        background: #f9faff !important;
        color: #243b80 !important;
        padding: 0.1rem 0.35rem;
        min-height: 2.5rem;
    }
    section[data-testid="stFileUploaderDropzone"] * {
        color: #243b80 !important;
    }
    section[data-testid="stFileUploaderDropzone"] [data-testid="stFileChip"] {
        background: #243b80 !important;
        color: #ffffff !important;
    }
    section[data-testid="stFileUploaderDropzone"] [data-testid="stFileChip"] * {
        color: #ffffff !important;
    }
    section[data-testid="stFileUploaderDropzone"] [data-testid="stFileChip"] button,
    section[data-testid="stFileUploaderDropzone"] [data-testid="stFileChip"] button * {
        color: #243b80 !important;
        fill: #243b80 !important;
    }
    .results-headings {
        display: grid;
        grid-template-columns: 1fr 1fr;
        margin: 0.1rem 0 0.2rem;
        color: #243b80;
        font-size: 0.8rem;
        font-weight: 700;
    }
    div[data-testid="stImage"] p {
        margin: 0.2rem 0 0 !important;
        padding: 0.2rem 0.3rem;
        border-radius: 6px;
        color: #172554 !important;
        background: #e9eefc;
        font-size: 0.72rem !important;
        font-weight: 700 !important;
        line-height: 1.2 !important;
        text-align: center;
    }
    </style>
    <div class="hero">
        <div class="hero-title">
            <p class="hero-kicker">PAN CARD · IMAGE COMPARISON</p>
            <h1>Tampering Check</h1>
        </div>
        <span class="credit">Made by <strong>Dilnawaz Ansari</strong></span>
    </div>
    """,
    unsafe_allow_html=True,
)

original_image = cv2.imread(str(REFERENCE_IMAGE))
if original_image is None:
    st.error(f"Could not read the reference image: {REFERENCE_IMAGE}")
    st.stop()

upload_column, score_column = st.columns([3, 1], gap="small")
with upload_column:
    uploaded_file = st.file_uploader(
        "Upload a PAN card image",
        type=["jpg", "jpeg", "png"],
        help="Supported formats: JPG and PNG.",
    )

if uploaded_file is None:
    with st.container(border=True):
        reference_column, guide_column = st.columns(2)
        with reference_column:
            st.image(
                original_image,
                channels="BGR",
                caption="Reference image used for comparison",
                width="stretch",
            )
        with guide_column:
            st.subheader("How it works")
            st.write(
                "The uploaded image is compared with the reference card. "
                "Red boxes mark areas that look different."
            )
            st.info(
                "The similarity score is a visual comparison, not proof "
                "that a PAN card is genuine."
            )
else:
    uploaded_image = cv2.imdecode(
        np.frombuffer(uploaded_file.getvalue(), dtype=np.uint8),
        cv2.IMREAD_COLOR,
    )
    if uploaded_image is None:
        st.error("The uploaded file could not be read as an image.")
        st.stop()

    original_image = cv2.resize(original_image, IMAGE_SIZE)
    uploaded_image = cv2.resize(uploaded_image, IMAGE_SIZE)

    original_gray = cv2.cvtColor(original_image, cv2.COLOR_BGR2GRAY)
    uploaded_gray = cv2.cvtColor(uploaded_image, cv2.COLOR_BGR2GRAY)

    score, difference = structural_similarity(
        original_gray,
        uploaded_gray,
        full=True,
    )
    difference = (difference * 255).astype("uint8")
    threshold = cv2.threshold(
        difference,
        0,
        255,
        cv2.THRESH_BINARY_INV | cv2.THRESH_OTSU,
    )[1]
    contours = cv2.findContours(
        threshold.copy(),
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE,
    )[-2]

    for contour in contours:
        x, y, width, height = cv2.boundingRect(contour)
        cv2.rectangle(
            uploaded_image,
            (x, y),
            (x + width, y + height),
            (0, 0, 255),
            2,
        )

    with score_column:
        st.metric("Similarity to reference", f"{score * 100:.2f}%")

    st.markdown(
        """
        <div class="results-headings">
            <span>Card comparison</span>
            <span>Difference analysis</span>
        </div>
        """,
        unsafe_allow_html=True,
    )
    reference_column, result_column, difference_column, threshold_column = (
        st.columns(4, gap="small")
    )
    with reference_column:
        st.image(
            original_image,
            channels="BGR",
            caption="Reference image",
            width=170,
        )
    with result_column:
        st.image(
            uploaded_image,
            channels="BGR",
            caption="Uploaded image · differences outlined",
            width=170,
        )
    with difference_column:
        st.image(
            difference,
            caption="Difference map",
            width=170,
        )
    with threshold_column:
        st.image(
            threshold,
            caption="Threshold map · detected areas",
            width=170,
        )
