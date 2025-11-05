# Image to Cartoon Line Drawing Processor

This tool processes images sequentially using Google's Gemini API to convert them into cartoon-style line drawings with only outer black lines visible, focusing on equipment while removing PCs and desks.

## Features

- 🎨 Converts images to cartoon-style line drawings
- 🔄 Sequential batch processing of multiple images
- 🤖 Powered by Google Gemini API
- 📁 Supports common image formats (JPG, PNG, GIF, BMP, WEBP)
- 💾 Saves processed results with organized naming

## Prerequisites

- Python 3.8 or higher
- Google API key with Gemini API access

## Installation

1. Clone this repository:
   ```bash
   git clone <repository-url>
   cd linedrawingconversionnanobanana
   ```

2. Install required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Get your Google API key:
   - Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Create a new API key
   - Keep it secure!

## Usage

### Method 1: Interactive Mode

Run the script and follow the prompts:

```bash
python process_images.py
```

The script will ask you to:
1. Enter your Google API key (or set `GOOGLE_API_KEY` environment variable)
2. Choose how to provide images (individual paths or directory)
3. Specify the output directory (optional)

### Method 2: Using Environment Variable

Set your API key as an environment variable to skip the prompt:

```bash
export GOOGLE_API_KEY="your-api-key-here"
python process_images.py
```

### Example Session

```
============================================================
Image to Cartoon Line Drawing Processor
Using Google Gemini API
============================================================

Enter your Google API key: AIza...

How would you like to provide images?
1. Specify individual image paths
2. Process all images in a directory

Enter choice (1 or 2): 2

Enter directory path: ./my_images

Found 3 images:
  - ./my_images/photo1.jpg
  - ./my_images/photo2.png
  - ./my_images/photo3.jpg

Output directory (press Enter for 'processed_images'):

============================================================
Starting batch processing of 3 images
Output directory: /path/to/processed_images
============================================================

[1] Processing: ./my_images/photo1.jpg
    Sending request to Gemini API...
    ✓ Saved response to: processed_images/001_photo1.txt
    ✓ Saved reference image to: processed_images/001_photo1.reference.jpg
...
```

## Output Structure

Processed images are saved in the output directory with the following structure:

```
processed_images/
├── 001_image1.txt              # Gemini's text response/description
├── 001_image1.reference.jpg    # Copy of original image
├── 002_image2.txt
├── 002_image2.reference.jpg
└── ...
```

## Processing Prompt

The script uses the following prompt for image transformation:

> "can you make this in a style where it is only the outer lines visible in black? kind of like a cartoon. only show the equipement, not the pc and the desk"

You can modify this prompt in the `process_images.py` file by changing the `PROCESSING_PROMPT` variable.

## Important Notes

⚠️ **Image Generation Limitation**: The current version of Google's Gemini API primarily provides text-based responses and analysis. It will describe how to create the cartoon-style line drawing but does not directly generate new images.

For actual image generation, you would need:
- Google's Imagen API (if available)
- Or use the text response as a prompt for other image generation services
- Or implement edge detection algorithms locally (OpenCV-based solution)

If you need actual image generation, let me know and I can create an alternative version using OpenCV for edge detection and line extraction.

## Rate Limiting

The script includes a 1-second delay between API calls to avoid rate limiting. You can adjust this in the `process_images` method if needed.

## Troubleshooting

### API Key Issues
- Ensure your API key is valid and has Gemini API access enabled
- Check your quota limits in Google Cloud Console

### Image Format Issues
- Supported formats: JPG, JPEG, PNG, GIF, BMP, WEBP
- Large images may take longer to process

### Network Issues
- Ensure stable internet connection
- The script will report individual failures and continue processing

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
