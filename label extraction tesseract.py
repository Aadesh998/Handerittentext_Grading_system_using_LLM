import os
from PIL import Image
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

input_base_path = 'Split_Dataset_extracted_2'
extracted_text_base_path = 'Extracted_Text_2'

os.makedirs(extracted_text_base_path, exist_ok=True)
os.makedirs(os.path.join(extracted_text_base_path, 'train'), exist_ok=True)
os.makedirs(os.path.join(extracted_text_base_path, 'test'), exist_ok=True)

def extract_text_from_label_images(input_folder, output_folder):
    for root, _, files in os.walk(input_folder):
        for file in files:
            if file.lower().endswith(('.png', '.jpg', '.jpeg')):
                image_path = os.path.join(root, file)
                output_text_path = os.path.join(output_folder, os.path.relpath(image_path, input_folder) + '.txt')
                
                os.makedirs(os.path.dirname(output_text_path), exist_ok=True)
                
                # Load the label image
                label_image = Image.open(image_path)
                
                # Extract text from the label image
                extracted_text = pytesseract.image_to_string(label_image)
                
                # Save the extracted text
                with open(output_text_path, 'w') as text_file:
                    text_file.write(extracted_text)

# Extract text from training labels
extract_text_from_label_images(os.path.join(input_base_path, 'train', 'label'), os.path.join(extracted_text_base_path, 'train'))

# Extract text from testing labels
extract_text_from_label_images(os.path.join(input_base_path, 'test', 'label'), os.path.join(extracted_text_base_path, 'test'))

print("Text extraction complete")
