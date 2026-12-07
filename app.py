import streamlit as st
import cv2
import numpy as np
from PIL import Image

st.set_page_config(
    page_title="Digital Image Processing Simulator",
    layout="wide"
)

st.title("Digital Image Processing Simulator")
st.write("Explore digital images through interactive image processing.")

uploaded_file = st.file_uploader(
    "Upload an image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("RGB")
    rgb_image = np.array(image)

    height, width, channels = rgb_image.shape
    total_pixels = width * height

    gray_image = cv2.cvtColor(
        rgb_image,
        cv2.COLOR_RGB2GRAY
    )

    st.header("Module 1: Digital Image Viewer")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Original RGB Image")
        st.image(rgb_image, use_container_width=True)

    with col2:
        st.subheader("Grayscale Image")
        st.image(gray_image, use_container_width=True)

    st.subheader("Image Information")

    col1, col2, col3 = st.columns(3)

    col1.metric("Width", f"{width} pixels")
    col2.metric("Height", f"{height} pixels")
    col3.metric("Color Channels", channels)

    st.subheader("Pixel Value Inspector")

    col1, col2 = st.columns(2)

    with col1:
        x = st.number_input(
            "Select X coordinate",
            min_value=0,
            max_value=width - 1,
            value=0
        )

    with col2:
        y = st.number_input(
            "Select Y coordinate",
            min_value=0,
            max_value=height - 1,
            value=0
        )

    pixel_rgb = rgb_image[int(y), int(x)]
    pixel_gray = gray_image[int(y), int(x)]

    col1, col2 = st.columns(2)

    col1.info(f"RGB Pixel Value: {pixel_rgb.tolist()}")
    col2.info(f"Grayscale Pixel Value: {int(pixel_gray)}")

    st.divider()

    st.header("Module 2: Bits and Bytes Analyzer")

    st.subheader("Pixel Analysis")

    bits_per_channel = 8
    bits_per_pixel = bits_per_channel * channels

    total_bits = total_pixels * bits_per_pixel
    total_bytes = total_bits / 8
    total_kb = total_bytes / 1024
    total_mb = total_bytes / (1024 * 1024)

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Pixels", f"{total_pixels:,}")
    col2.metric("Bits Per Pixel", f"{bits_per_pixel} bits")
    col3.metric("Bits Per Channel", f"{bits_per_channel} bits")

    st.subheader("Memory Analysis")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Bits", f"{total_bits:,}")
    col2.metric("Memory in Bytes", f"{total_bytes:,.0f}")
    col3.metric("Memory in KB", f"{total_kb:,.2f} KB")

    st.metric("Uncompressed Image Memory", f"{total_mb:.2f} MB")

    st.subheader("RGB and Grayscale Memory Comparison")

    gray_total_bytes = total_pixels
    gray_total_mb = gray_total_bytes / (1024 * 1024)

    col1, col2 = st.columns(2)

    with col1:
        st.info(
            f"RGB Image\n\n"
            f"Bits per pixel: 24\n\n"
            f"Memory: {total_mb:.2f} MB"
        )

    with col2:
        st.success(
            f"Grayscale Image\n\n"
            f"Bits per pixel: 8\n\n"
            f"Memory: {gray_total_mb:.2f} MB"
        )

    memory_reduction = (
        (total_bytes - gray_total_bytes) / total_bytes
    ) * 100

    st.write(
        f"**Memory reduction after grayscale conversion: "
        f"{memory_reduction:.2f}%**"
    )

    st.subheader("Individual Pixel Bit Analysis")

    selected_pixel = rgb_image[int(y), int(x)]
    channel_names = ["Red", "Green", "Blue"]

    for index, channel_name in enumerate(channel_names):
        value = int(selected_pixel[index])
        binary_value = format(value, "08b")

        st.write(
            f"**{channel_name}:** {value} "
            f"| Binary: `{binary_value}`"
        )

    st.divider()

    st.header("Module 3: Image Sampling")

    st.write(
        "Reduce image resolution by selecting pixels "
        "at regular intervals."
    )

    factor = st.selectbox(
        "Select Sampling Factor",
        options=[2, 4, 8],
        index=0
    )

    sampled_image = rgb_image[::factor, ::factor]

    sampled_height, sampled_width, _ = sampled_image.shape
    sampled_pixels = sampled_width * sampled_height

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Original Image")
        st.image(rgb_image, use_container_width=True)
        st.write(f"Width: {width} pixels")
        st.write(f"Height: {height} pixels")
        st.write(f"Total Pixels: {total_pixels:,}")

    with col2:
        st.subheader(f"Sampled Image (Factor {factor})")
        st.image(sampled_image, use_container_width=True)
        st.write(f"Width: {sampled_width} pixels")
        st.write(f"Height: {sampled_height} pixels")
        st.write(f"Total Pixels: {sampled_pixels:,}")

    st.subheader("Sampling Analysis")

    col1, col2, col3 = st.columns(3)

    col1.metric("Sampling Factor", f"{factor}x")
    col2.metric("Original Pixels", f"{total_pixels:,}")
    col3.metric("Sampled Pixels", f"{sampled_pixels:,}")

    reduction = (
        (total_pixels - sampled_pixels) / total_pixels
    ) * 100

    st.metric("Pixel Count Reduction", f"{reduction:.2f}%")

    st.write(
        f"**Sampling Operation:** "
        f"rgb_image[::{factor}, ::{factor}]"
    )

    st.divider()

    st.header("Module 4: Image Quantization")

    st.write(
        "Reduce the number of intensity levels in a grayscale image."
    )

    levels = st.selectbox(
        "Select Intensity Levels",
        options=[2, 4, 8, 16],
        index=1
    )

    quantized_image = np.round(
        gray_image.astype(np.float32) / 255 * (levels - 1)
    ) * (255 / (levels - 1))

    quantized_image = quantized_image.astype(np.uint8)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Original Grayscale Image")
        st.image(gray_image, use_container_width=True)

    with col2:
        st.subheader(f"Quantized Image ({levels} Levels)")
        st.image(quantized_image, use_container_width=True)

    original_unique = np.unique(gray_image)
    quantized_unique = np.unique(quantized_image)

    st.subheader("Intensity Level Analysis")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Original Intensity Levels",
        len(original_unique)
    )

    col2.metric(
        "Selected Quantization Levels",
        levels
    )

    col3.metric(
        "Actual Levels Used",
        len(quantized_unique)
    )

    st.subheader("Quantization Details")

    st.write(
        f"**Original intensity range:** "
        f"0 to 255"
    )

    st.write(
        f"**Quantization interval:** "
        f"{255 / (levels - 1):.2f}"
    )

    st.write("**Possible Quantized Intensity Values:**")

    possible_values = [
        round(i * 255 / (levels - 1))
        for i in range(levels)
    ]

    st.code(str(possible_values))

    st.subheader("Visual Quality Comparison")

    difference = np.abs(
        gray_image.astype(np.int16) -
        quantized_image.astype(np.int16)
    )

    mean_error = np.mean(difference)

    st.metric(
        "Mean Absolute Intensity Error",
        f"{mean_error:.2f}"
    )

    st.write(
        "Higher quantization levels generally preserve "
        "more intensity detail, while lower levels produce "
        "a more posterized appearance."
    )

else:
    st.info("Upload a JPG or PNG image to begin.")
