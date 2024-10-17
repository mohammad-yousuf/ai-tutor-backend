import base64
import io
from typing import List

import pymupdf
from PIL import Image


def image_to_base64(image: Image.Image) -> str:
    buffered = io.BytesIO()
    image.save(buffered, format="PNG")
    img_bytes = buffered.getvalue()
    img_base64 = base64.b64encode(img_bytes).decode("utf-8")
    return img_base64


def convert_pdf_to_images(file_content: bytes) -> List[Image.Image]:
    pdf_document = pymupdf.open(stream=file_content, filetype="pdf")
    images = []
    for page_number in range(len(pdf_document)):
        page = pdf_document.load_page(page_number)
        pix = page.get_pixmap()
        img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)  # type: ignore
        images.append(img)

    return images
