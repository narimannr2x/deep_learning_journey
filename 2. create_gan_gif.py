import os
import glob
from PIL import Image
import re

def create_gan_progress_gif(output_folder="output", output_gif="gan_progress.gif", duration=200):
    """
    Create a GIF showing GAN training progress across epochs.
    
    Args:
        output_folder (str): Path to folder containing epoch images
        output_gif (str): Name of output GIF file
        duration (int): Duration in milliseconds for each frame
    """
    # Get all epoch PNG files and sort them numerically
    image_pattern = os.path.join(output_folder, "epoch_*.png")
    image_files = glob.glob(image_pattern)
    
    if not image_files:
        print(f"No epoch images found in {output_folder}")
        return
    
    # Sort files by epoch number
    def extract_epoch_number(filename):
        match = re.search(r'epoch_(\d+)\.png', filename)
        return int(match.group(1)) if match else 0
    
    image_files.sort(key=extract_epoch_number)
    
    print(f"Found {len(image_files)} epoch images")
    print(f"Epoch range: {extract_epoch_number(image_files[0])} to {extract_epoch_number(image_files[-1])}")
    
    # Load all images
    images = []
    for img_path in image_files:
        try:
            img = Image.open(img_path)
            # Convert to RGB if necessary (in case of RGBA)
            if img.mode != 'RGB':
                img = img.convert('RGB')
            images.append(img)
            epoch_num = extract_epoch_number(img_path)
            print(f"Loaded epoch {epoch_num}")
        except Exception as e:
            print(f"Error loading {img_path}: {e}")
    
    if not images:
        print("No images could be loaded")
        return
    
    # Create GIF
    print(f"Creating GIF with {len(images)} frames...")
    images[0].save(
        output_gif,
        save_all=True,
        append_images=images[1:],
        duration=duration,
        loop=0,
        optimize=True
    )
    
    print(f"GIF created successfully: {output_gif}")
    print(f"Frame duration: {duration}ms")

if __name__ == "__main__":
    # Create the GIF
    create_gan_progress_gif(
        output_folder="output",
        output_gif="gan_training_progress.gif",
        duration=300  # 800ms per frame for better viewing
    )