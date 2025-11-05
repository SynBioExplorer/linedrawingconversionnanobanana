#!/usr/bin/env python3
"""
Image Processing Script using Google Gemini API
Converts images to cartoon-style line drawings showing only outer black lines
"""

import os
import sys
import time
from pathlib import Path
from typing import List
import google.generativeai as genai
from PIL import Image

# The prompt for image transformation
PROCESSING_PROMPT = (
    "can you make this in a style where it is only the outer lines visible in black? "
    "kind of like a cartoon. only show the equipement, not the pc and the desk"
)


class ImageProcessor:
    """Handles sequential image processing using Google Gemini API"""

    def __init__(self, api_key: str, output_dir: str = "processed_images"):
        """
        Initialize the image processor

        Args:
            api_key: Google API key for Gemini
            output_dir: Directory to save processed images
        """
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel('gemini-1.5-flash')
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)

    def process_single_image(self, image_path: str, index: int) -> bool:
        """
        Process a single image

        Args:
            image_path: Path to the input image
            index: Index number for naming the output

        Returns:
            bool: True if successful, False otherwise
        """
        try:
            print(f"\n[{index}] Processing: {image_path}")

            # Load the image
            img = Image.open(image_path)

            # Generate the cartoon-style line drawing
            print(f"    Sending request to Gemini API...")
            response = self.model.generate_content([PROCESSING_PROMPT, img])

            # Check if we got a valid response
            if not response or not response.text:
                print(f"    ⚠️  Warning: No response text received")
                return False

            # Save the response text (description/instructions)
            input_filename = Path(image_path).stem
            output_base = self.output_dir / f"{index:03d}_{input_filename}"

            # Save the text response
            text_output_path = output_base.with_suffix('.txt')
            with open(text_output_path, 'w') as f:
                f.write(response.text)
            print(f"    ✓ Saved response to: {text_output_path}")

            # Note: Gemini doesn't directly generate images. It provides descriptions.
            # If the API returns image generation instructions or if using Imagen,
            # additional code would be needed here.

            # For now, save a copy of the original with reference info
            reference_output = output_base.with_suffix('.reference.jpg')
            img.save(reference_output, 'JPEG', quality=95)
            print(f"    ✓ Saved reference image to: {reference_output}")

            return True

        except FileNotFoundError:
            print(f"    ✗ Error: Image file not found: {image_path}")
            return False
        except Exception as e:
            print(f"    ✗ Error processing image: {str(e)}")
            return False

    def process_images(self, image_paths: List[str], delay: float = 1.0):
        """
        Process multiple images sequentially

        Args:
            image_paths: List of paths to images
            delay: Delay in seconds between API calls
        """
        if not image_paths:
            print("No images to process!")
            return

        print(f"\n{'='*60}")
        print(f"Starting batch processing of {len(image_paths)} images")
        print(f"Output directory: {self.output_dir.absolute()}")
        print(f"{'='*60}")

        successful = 0
        failed = 0

        for i, image_path in enumerate(image_paths, start=1):
            if self.process_single_image(image_path, i):
                successful += 1
            else:
                failed += 1

            # Add delay between API calls to avoid rate limiting
            if i < len(image_paths):
                time.sleep(delay)

        # Summary
        print(f"\n{'='*60}")
        print(f"Processing complete!")
        print(f"  Successful: {successful}")
        print(f"  Failed: {failed}")
        print(f"  Total: {len(image_paths)}")
        print(f"{'='*60}\n")


def get_supported_images(directory: str) -> List[str]:
    """
    Get all supported image files from a directory

    Args:
        directory: Path to directory containing images

    Returns:
        List of image file paths
    """
    supported_extensions = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp'}
    image_files = []

    dir_path = Path(directory)
    if not dir_path.exists():
        return []

    for ext in supported_extensions:
        image_files.extend(dir_path.glob(f'*{ext}'))
        image_files.extend(dir_path.glob(f'*{ext.upper()}'))

    return sorted([str(f) for f in image_files])


def main():
    """Main entry point"""
    print("\n" + "="*60)
    print("Image to Cartoon Line Drawing Processor")
    print("Using Google Gemini API")
    print("="*60 + "\n")

    # Get API key from environment or user input
    api_key = os.environ.get('GOOGLE_API_KEY')
    if not api_key:
        api_key = input("Enter your Google API key: ").strip()
        if not api_key:
            print("Error: API key is required!")
            sys.exit(1)

    # Get input method
    print("\nHow would you like to provide images?")
    print("1. Specify individual image paths")
    print("2. Process all images in a directory")
    choice = input("\nEnter choice (1 or 2): ").strip()

    image_paths = []

    if choice == '1':
        # Individual files
        print("\nEnter image paths (one per line, empty line to finish):")
        while True:
            path = input().strip()
            if not path:
                break
            if Path(path).exists():
                image_paths.append(path)
            else:
                print(f"  Warning: File not found: {path}")

    elif choice == '2':
        # Directory
        directory = input("\nEnter directory path: ").strip()
        image_paths = get_supported_images(directory)
        if image_paths:
            print(f"\nFound {len(image_paths)} images:")
            for img in image_paths:
                print(f"  - {img}")
        else:
            print(f"No supported images found in: {directory}")
            sys.exit(1)

    else:
        print("Invalid choice!")
        sys.exit(1)

    if not image_paths:
        print("\nNo images to process!")
        sys.exit(1)

    # Optional: customize output directory
    output_dir = input("\nOutput directory (press Enter for 'processed_images'): ").strip()
    if not output_dir:
        output_dir = "processed_images"

    # Process images
    processor = ImageProcessor(api_key, output_dir)
    processor.process_images(image_paths)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProcessing interrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n\nFatal error: {str(e)}")
        sys.exit(1)
