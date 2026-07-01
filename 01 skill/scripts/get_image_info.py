#!/usr/bin/env python3
"""
Get information about an image file or URL.
"""

import sys
import argparse
from PIL import Image
import requests
from io import BytesIO


def load_image(source):
    """Load image from file path or URL."""
    if source.startswith(('http://', 'https://')):
        response = requests.get(source)
        response.raise_for_status()
        return Image.open(BytesIO(response.content))
    else:
        return Image.open(source)


def main():
    parser = argparse.ArgumentParser(description='Get image information')
    parser.add_argument('input', help='Input image path or URL')
    
    args = parser.parse_args()
    
    try:
        img = load_image(args.input)
        
        print(f"Format: {img.format}")
        print(f"Size: {img.size[0]}x{img.size[1]}")
        print(f"Mode: {img.mode}")
        
        # Get additional info if available
        if hasattr(img, 'info'):
            if 'dpi' in img.info:
                print(f"DPI: {img.info['dpi']}")
        
        # Estimate file size if from file
        if not args.input.startswith(('http://', 'https://')):
            import os
            file_size = os.path.getsize(args.input)
            print(f"File size: {file_size:,} bytes ({file_size / 1024:.1f} KB)")
        
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
