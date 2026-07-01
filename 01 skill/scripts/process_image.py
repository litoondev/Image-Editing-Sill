#!/usr/bin/env python3
"""
Image processing script for basic edits and color adjustments.
Supports both local files and URLs.
"""

import sys
import argparse
from PIL import Image, ImageEnhance
import requests
from io import BytesIO
from pathlib import Path


def load_image(source):
    """Load image from file path or URL."""
    if source.startswith(('http://', 'https://')):
        response = requests.get(source)
        response.raise_for_status()
        return Image.open(BytesIO(response.content))
    else:
        return Image.open(source)


def resize_image(img, width, height, maintain_aspect=True):
    """Resize image to specified dimensions."""
    if maintain_aspect:
        img.thumbnail((width, height), Image.Resampling.LANCZOS)
        return img
    else:
        return img.resize((width, height), Image.Resampling.LANCZOS)


def rotate_image(img, angle):
    """Rotate image by specified angle (degrees)."""
    return img.rotate(angle, expand=True)


def crop_image(img, left, top, right, bottom):
    """Crop image to specified box (left, top, right, bottom)."""
    return img.crop((left, top, right, bottom))


def flip_image(img, direction):
    """Flip image horizontally or vertically."""
    if direction.lower() == 'horizontal':
        return img.transpose(Image.FLIP_LEFT_RIGHT)
    elif direction.lower() == 'vertical':
        return img.transpose(Image.FLIP_TOP_BOTTOM)
    else:
        raise ValueError("Direction must be 'horizontal' or 'vertical'")


def adjust_brightness(img, factor):
    """Adjust image brightness. Factor: 0.0=black, 1.0=original, >1.0=brighter."""
    enhancer = ImageEnhance.Brightness(img)
    return enhancer.enhance(factor)


def adjust_contrast(img, factor):
    """Adjust image contrast. Factor: 0.0=gray, 1.0=original, >1.0=more contrast."""
    enhancer = ImageEnhance.Contrast(img)
    return enhancer.enhance(factor)


def adjust_saturation(img, factor):
    """Adjust color saturation. Factor: 0.0=grayscale, 1.0=original, >1.0=more saturated."""
    enhancer = ImageEnhance.Color(img)
    return enhancer.enhance(factor)


def adjust_sharpness(img, factor):
    """Adjust image sharpness. Factor: 0.0=blurred, 1.0=original, >1.0=sharper."""
    enhancer = ImageEnhance.Sharpness(img)
    return enhancer.enhance(factor)


def main():
    parser = argparse.ArgumentParser(description='Process images with various operations')
    parser.add_argument('input', help='Input image path or URL')
    parser.add_argument('output', help='Output image path')
    parser.add_argument('--operation', required=True, 
                       choices=['resize', 'rotate', 'crop', 'flip', 'brightness', 
                               'contrast', 'saturation', 'sharpness'],
                       help='Operation to perform')
    
    # Operation-specific arguments
    parser.add_argument('--width', type=int, help='Width for resize')
    parser.add_argument('--height', type=int, help='Height for resize')
    parser.add_argument('--maintain-aspect', action='store_true', 
                       help='Maintain aspect ratio when resizing')
    parser.add_argument('--angle', type=float, help='Rotation angle in degrees')
    parser.add_argument('--left', type=int, help='Left coordinate for crop')
    parser.add_argument('--top', type=int, help='Top coordinate for crop')
    parser.add_argument('--right', type=int, help='Right coordinate for crop')
    parser.add_argument('--bottom', type=int, help='Bottom coordinate for crop')
    parser.add_argument('--direction', choices=['horizontal', 'vertical'], 
                       help='Flip direction')
    parser.add_argument('--factor', type=float, 
                       help='Adjustment factor (brightness/contrast/saturation/sharpness)')
    parser.add_argument('--format', help='Output format (PNG, JPEG, etc.)')
    parser.add_argument('--quality', type=int, default=95, 
                       help='JPEG quality (1-100, default: 95)')
    
    args = parser.parse_args()
    
    # Load image
    try:
        img = load_image(args.input)
        print(f"Loaded image: {img.size[0]}x{img.size[1]}, mode: {img.mode}")
    except Exception as e:
        print(f"Error loading image: {e}", file=sys.stderr)
        sys.exit(1)
    
    # Perform operation
    try:
        if args.operation == 'resize':
            if not args.width or not args.height:
                print("Error: --width and --height required for resize", file=sys.stderr)
                sys.exit(1)
            img = resize_image(img, args.width, args.height, args.maintain_aspect)
            
        elif args.operation == 'rotate':
            if args.angle is None:
                print("Error: --angle required for rotate", file=sys.stderr)
                sys.exit(1)
            img = rotate_image(img, args.angle)
            
        elif args.operation == 'crop':
            if None in [args.left, args.top, args.right, args.bottom]:
                print("Error: --left, --top, --right, --bottom required for crop", 
                      file=sys.stderr)
                sys.exit(1)
            img = crop_image(img, args.left, args.top, args.right, args.bottom)
            
        elif args.operation == 'flip':
            if not args.direction:
                print("Error: --direction required for flip", file=sys.stderr)
                sys.exit(1)
            img = flip_image(img, args.direction)
            
        elif args.operation == 'brightness':
            if args.factor is None:
                print("Error: --factor required for brightness adjustment", file=sys.stderr)
                sys.exit(1)
            img = adjust_brightness(img, args.factor)
            
        elif args.operation == 'contrast':
            if args.factor is None:
                print("Error: --factor required for contrast adjustment", file=sys.stderr)
                sys.exit(1)
            img = adjust_contrast(img, args.factor)
            
        elif args.operation == 'saturation':
            if args.factor is None:
                print("Error: --factor required for saturation adjustment", file=sys.stderr)
                sys.exit(1)
            img = adjust_saturation(img, args.factor)
            
        elif args.operation == 'sharpness':
            if args.factor is None:
                print("Error: --factor required for sharpness adjustment", file=sys.stderr)
                sys.exit(1)
            img = adjust_sharpness(img, args.factor)
    
    except Exception as e:
        print(f"Error processing image: {e}", file=sys.stderr)
        sys.exit(1)
    
    # Save image
    try:
        output_path = Path(args.output)
        save_kwargs = {}
        
        # Determine format
        if args.format:
            save_format = args.format.upper()
        else:
            save_format = output_path.suffix[1:].upper() if output_path.suffix else 'PNG'
        
        # Add quality for JPEG
        if save_format in ['JPEG', 'JPG']:
            save_kwargs['quality'] = args.quality
            # Convert RGBA to RGB for JPEG
            if img.mode == 'RGBA':
                rgb_img = Image.new('RGB', img.size, (255, 255, 255))
                rgb_img.paste(img, mask=img.split()[3])
                img = rgb_img
        
        img.save(args.output, format=save_format, **save_kwargs)
        print(f"Saved to: {args.output} ({img.size[0]}x{img.size[1]}, format: {save_format})")
        
    except Exception as e:
        print(f"Error saving image: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
