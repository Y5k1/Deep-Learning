
import streamlit as st
import cv2
import numpy as np
from PIL import Image
from io import BytesIO

st.set_page_config(
    page_title="Pixel Studio",
    page_icon="📷",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: #10141f;
    color: #f1f5f9;
}
[data-testid="stSidebar"] {
    background: #171d2b;
}
.block-container {
    padding-top: 2rem;
    max-width: 1200px;
}
h1, h2, h3 {
    color: #f8fafc;
}
.subtitle {
    color: #94a3b8;
    margin-bottom: 25px;
}
.preview-card {
    background: #1b2434;
    padding: 15px;
    border-radius: 12px;
}
div[data-testid="stMetric"] {
    background: #1b2434;
    padding: 12px;
    border-radius: 10px;
}
.stButton button, .stDownloadButton button {
    border-radius: 8px;
}
</style>
""", unsafe_allow_html=True)


def convert_image(image, mode):
    if mode == "Grayscale":
        if len(image.shape) == 3:
            return cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        return image
    else:
        if len(image.shape) == 2:
            return cv2.cvtColor(image, cv2.COLOR_GRAY2RGB)
        return image


def resize_image(image, scale):
    height, width = image.shape[:2]
    new_width = int(width * scale)
    new_height = int(height * scale)
    return cv2.resize(image, (new_width, new_height))


def translate_image(image, x, y):
    height, width = image.shape[:2]
    matrix = np.float32([[1, 0, x], [0, 1, y]])
    return cv2.warpAffine(image, matrix, (width, height))


def rotate_image(image, angle):
    height, width = image.shape[:2]
    center = (width // 2, height // 2)
    matrix = cv2.getRotationMatrix2D(center, angle, 1.0)
    return cv2.warpAffine(image, matrix, (width, height))


def image_to_bytes(image):
    pil_image = Image.fromarray(image)
    buffer = BytesIO()
    pil_image.save(buffer, format="PNG")
    return buffer.getvalue()


st.sidebar.title("PIXEL STUDIO")
st.sidebar.caption("Image Editing Workspace")
st.sidebar.divider()

uploaded_file = st.sidebar.file_uploader(
    "Upload your photograph",
    type=["jpg", "jpeg", "png"]
)

mode = st.sidebar.radio(
    "Image Mode",
    ["Colour", "Grayscale"]
)

st.sidebar.divider()

tool = st.sidebar.selectbox(
    "Choose Editing Tool",
    ["Scaling", "Translation", "Rotation"]
)

st.sidebar.caption("Upload an image and select a tool to begin.")

st.title("Pixel Studio")
st.markdown(
    '<p class="subtitle">A simple workspace for image transformations.</p>',
    unsafe_allow_html=True
)

if uploaded_file is None:
    st.info("Upload an image from the sidebar to start editing.")
    st.markdown("### Available transformations")
    col1, col2, col3 = st.columns(3)

    with col1:
        st.subheader("Scaling")
        st.write("Resize images to 50%, 150%, or 200%.")

    with col2:
        st.subheader("Translation")
        st.write("Move images horizontally and vertically.")

    with col3:
        st.subheader("Rotation")
        st.write("Rotate images by 45°, 90°, or 180°.")

else:
    file_bytes = np.asarray(
        bytearray(uploaded_file.read()),
        dtype=np.uint8
    )
    original = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
    original = cv2.cvtColor(original, cv2.COLOR_BGR2RGB)

    original = convert_image(original, mode)

    height, width = original.shape[:2]

    st.markdown("### Image Information")

    info1, info2, info3 = st.columns(3)
    info1.metric("Width", f"{width} px")
    info2.metric("Height", f"{height} px")
    info3.metric("Image Mode", mode)

    st.divider()

    st.markdown(f"### {tool} Workspace")

    if tool == "Scaling":
        scale_label = st.selectbox(
            "Select Scaling Percentage",
            ["50%", "150%", "200%"]
        )

        scale_values = {
            "50%": 0.5,
            "150%": 1.5,
            "200%": 2.0
        }

        scale = scale_values[scale_label]
        edited = resize_image(original, scale)
        filename = f"scaled_{scale_label.replace('%', 'percent')}.png"

    elif tool == "Translation":
        control1, control2 = st.columns(2)

        with control1:
            x = st.slider(
                "Horizontal Movement (X)",
                -300, 300, 0
            )

        with control2:
            y = st.slider(
                "Vertical Movement (Y)",
                -300, 300, 0
            )

        edited = translate_image(original, x, y)
        filename = f"translated_x{x}_y{y}.png"

    else:
        angle = st.selectbox(
            "Select Rotation Angle",
            [45, 90, 180]
        )

        edited = rotate_image(original, angle)
        filename = f"rotated_{angle}_degrees.png"

    st.markdown("#### Preview")

    left, right = st.columns(2)

    with left:
        st.markdown("**Original Image**")
        st.image(original, width="stretch")

    with right:
        st.markdown("**Transformed Image**")
        st.image(edited, width="stretch")

    st.download_button(
        "Download Current Transformation",
        data=image_to_bytes(edited),
        file_name=filename,
        mime="image/png",
        type="primary",
        use_container_width=True
    )

    st.divider()

    with st.expander("Export All Transformations"):
        st.caption(
            "Download each transformation as a separate PNG file."
        )

        exports = {
            "Scaling 50%": (
                resize_image(original, 0.5),
                "scaling_50.png"
            ),
            "Scaling 150%": (
                resize_image(original, 1.5),
                "scaling_150.png"
            ),
            "Scaling 200%": (
                resize_image(original, 2.0),
                "scaling_200.png"
            ),
            "Translation": (
                translate_image(
                    original,
                    x if tool == "Translation" else 100,
                    y if tool == "Translation" else 100
                ),
                "translation.png"
            ),
            "Rotation 45°": (
                rotate_image(original, 45),
                "rotation_45.png"
            ),
            "Rotation 90°": (
                rotate_image(original, 90),
                "rotation_90.png"
            ),
            "Rotation 180°": (
                rotate_image(original, 180),
                "rotation_180.png"
            )
        }

        export_columns = st.columns(3)

        for index, (label, (result, file_name)) in enumerate(exports.items()):
            with export_columns[index % 3]:
                st.download_button(
                    f"Download {label}",
                    data=image_to_bytes(result),
                    file_name=file_name,
                    mime="image/png",
                    key=f"download_{index}",
                    use_container_width=True
                )

    st.caption(
        "Note: Translation and rotation retain the original canvas size. "
        "Some image portions may be cropped or show empty background."
    )
