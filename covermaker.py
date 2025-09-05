import img2pdf
from PIL import Image # Pillow is often used alongside img2pdf for image handling

# Define image and PDF paths
img_path = ""
pdf_path = "cov.pdf"

# Open the image using Pillow (optional, img2pdf can also take a filename)
image = Image.open(img_path)

# Convert image to PDF bytes
pdf_bytes = img2pdf.convert(image.filename)

# Write the PDF bytes to a file
with open(pdf_path, "wb") as file:
    file.write(pdf_bytes)

print(f"Image '{img_path}' converted to PDF '{pdf_path}' successfully.")