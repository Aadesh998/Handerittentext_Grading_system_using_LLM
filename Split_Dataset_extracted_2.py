import os
import cv2
from PIL import Image
from sklearn.model_selection import train_test_split

input_base_path = 'data'
output_base_path = 'Split_Dataset_extracted_2'

os.makedirs(output_base_path, exist_ok=True)
os.makedirs(os.path.join(output_base_path, 'train', 'handwriting'), exist_ok=True)
os.makedirs(os.path.join(output_base_path, 'train', 'label'), exist_ok=True)
os.makedirs(os.path.join(output_base_path, 'test', 'handwriting'), exist_ok=True)
os.makedirs(os.path.join(output_base_path, 'test', 'label'), exist_ok=True)

# Process and save the images
def process_and_save_image(image_path, output_handwriting_path, output_label_path):
    # Load the image
    image = cv2.imread(image_path)
    
    if image is None:
        print(f"Failed to load image: {image_path}")
        return
    
    # Dimensions of the image
    height, width, _ = image.shape
    
    # Exclude header and footer (bottom unspecified part)
    header_end = int(height * 0.08)
    footer_start = height 
    
    # Image dividing regions
    label_y_start = header_end
    label_y_end = label_y_start + int(height * 0.115)
    handwriting_y_start = label_y_end
    handwriting_y_end = int(height * 0.78)
    
    # Label and handwriting regions
    label_image = image[label_y_start:label_y_end, :]
    handwriting_image = image[handwriting_y_start:handwriting_y_end, :]
    
    # Convert the extracted regions to images
    label_pil = Image.fromarray(cv2.cvtColor(label_image, cv2.COLOR_BGR2RGB))
    handwriting_pil = Image.fromarray(cv2.cvtColor(handwriting_image, cv2.COLOR_BGR2RGB))
    
    # Save the images
    label_pil.save(output_label_path)
    handwriting_pil.save(output_handwriting_path)

all_images = []

# Walk through the input directory
for root, _, files in os.walk(input_base_path):
    for file in files:
        if file.lower().endswith(('.png', '.jpg', '.jpeg')):
            image_path = os.path.join(root, file)
            all_images.append(image_path)

# Debug statement to confirm image discovery
print(f"Total images found: {len(all_images)}")
if len(all_images) == 0:
    print("No images found in the specified directory.")
    exit()

# Split the dataset into training and testing
train_images, test_images = train_test_split(all_images, test_size=0.2, random_state=42)

# Process training images
for image_path in train_images:
    relative_path = os.path.relpath(image_path, input_base_path)
    output_handwriting_path = os.path.join(output_base_path, 'train', 'handwriting', relative_path)
    output_label_path = os.path.join(output_base_path, 'train', 'label', relative_path)
    
    os.makedirs(os.path.dirname(output_handwriting_path), exist_ok=True)
    os.makedirs(os.path.dirname(output_label_path), exist_ok=True)
    
    process_and_save_image(image_path, output_handwriting_path, output_label_path)

# Process testing images
for image_path in test_images:
    relative_path = os.path.relpath(image_path, input_base_path)
    output_handwriting_path = os.path.join(output_base_path, 'test', 'handwriting', relative_path)
    output_label_path = os.path.join(output_base_path, 'test', 'label', relative_path)
    
    os.makedirs(os.path.dirname(output_handwriting_path), exist_ok=True)
    os.makedirs(os.path.dirname(output_label_path), exist_ok=True)
    
    process_and_save_image(image_path, output_handwriting_path, output_label_path)

print("Processing complete")
