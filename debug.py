from unstructured.partition.pdf import partition_pdf
from unstructured.partition.utils.constants import PartitionStrategy
import os

# Create the directory manually to be safe
os.makedirs("figures_debug", exist_ok=True)

print("--- Analyzing Elements ---")
elements = partition_pdf(
    filename="pdfs/test.pdf",  # Update with your PDF path
    strategy=PartitionStrategy.HI_RES,      # Forces OCR/Vision
    extract_image_block_types=["Image", "Table"],
    extract_image_block_output_dir="figures_debug",
)

# Count what we found
image_count = 0
table_count = 0

for el in elements:
    el_type = el.category
    if el_type == "Image":
        image_count += 1
        print(f"📸 Found Image on page {el.metadata.page_number}")
    elif el_type == "Table":
        table_count += 1
        print(f"📊 Found Table on page {el.metadata.page_number}")

print(f"\nSummary: Found {image_count} images and {table_count} tables.")