import os
import glob
from reportlab.pdfgen import canvas
import PIL.Image

def _get_image_size(image_path):
    """Gets the width and height of an image."""
    try:
        with PIL.Image.open(image_path) as img:
            return img.size
    except Exception as e:
        print(f"Could not get size for image {image_path}: {e}")
        return None, None

def create_pdf_from_images(image_folder, pdf_path, page_size=(840, 1132)):
    """
    Creates a PDF from all .jpg images in a given folder.

    The images are sorted numerically based on their filenames.
    """
    image_paths = glob.glob(os.path.join(image_folder, '*.jpg'))
    if not image_paths:
        print(f"No .jpg images found in {image_folder}")
        return

    # Sort images based on the number in their filename (e.g., '1.jpg', '2.jpg')
    try:
        image_paths.sort(key=lambda x: int(os.path.splitext(os.path.basename(x))[0]))
    except ValueError as e:
        print(f"Warning: Could not sort images numerically in {image_folder}. Using default sort. Error: {e}")
        image_paths.sort()

    pdf = canvas.Canvas(pdf_path, pagesize=page_size)

    print(f"Creating PDF for {len(image_paths)} images from {image_folder}...")
    for image_path in image_paths:
        # Draw the image, fitting it to the page width while preserving aspect ratio
        pdf.drawImage(image_path, 0, 0, width=page_size[0], preserveAspectRatio=True, anchor='c')
        pdf.showPage()

    pdf.save()
    print(f"Successfully created PDF: {pdf_path}")
