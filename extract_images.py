from pypdf import PdfReader
from PIL import Image
import io

try:
    reader = PdfReader("Shreyas A CV 2.pdf")
    count = 0
    for page in reader.pages:
        for image_file_object in page.images:
            with open(f"static/images/{image_file_object.name}", "wb") as fp:
                fp.write(image_file_object.data)
                count += 1
    print(f"Extracted {count} images.")
except Exception as e:
    print(f"Error: {e}")
