# Image Processing Reference

## Color Adjustment Factors

### Brightness
- **Factor < 1.0**: Darker image
  - 0.0: Completely black
  - 0.5: Half brightness
- **Factor = 1.0**: Original image (no change)
- **Factor > 1.0**: Brighter image
  - 1.5: 50% brighter
  - 2.0: Double brightness

**Typical ranges**: 0.5 to 2.0
**Common adjustments**: ±0.2 to ±0.5 for subtle changes

### Contrast
- **Factor < 1.0**: Lower contrast (flatter, more gray)
  - 0.0: Completely gray
  - 0.5: Half contrast
- **Factor = 1.0**: Original image (no change)
- **Factor > 1.0**: Higher contrast (more dramatic)
  - 1.5: 50% more contrast
  - 2.0: Double contrast

**Typical ranges**: 0.5 to 2.0
**Common adjustments**: ±0.2 to ±0.5 for subtle changes

### Saturation (Color Intensity)
- **Factor < 1.0**: Less saturated (more washed out)
  - 0.0: Grayscale (no color)
  - 0.5: Half saturation
- **Factor = 1.0**: Original image (no change)
- **Factor > 1.0**: More saturated (more vibrant)
  - 1.5: 50% more saturated
  - 2.0: Double saturation

**Typical ranges**: 0.0 to 2.0
**Common adjustments**: ±0.2 to ±0.5 for subtle changes
**Special case**: 0.0 for grayscale conversion

### Sharpness
- **Factor < 1.0**: Blurred/softer
  - 0.0: Maximum blur
  - 0.5: Softened
- **Factor = 1.0**: Original image (no change)
- **Factor > 1.0**: Sharper
  - 1.5: 50% sharper
  - 2.0: Very sharp

**Typical ranges**: 0.5 to 2.0
**Common adjustments**: ±0.2 to ±0.5 for subtle changes
**Warning**: High values (>2.0) can introduce artifacts

## Image Formats

### PNG (Portable Network Graphics)
- **Best for**: Graphics, logos, images with transparency, screenshots
- **Compression**: Lossless
- **Transparency**: Yes (full alpha channel)
- **File size**: Larger than JPEG
- **Quality**: No quality loss

### JPEG (Joint Photographic Experts Group)
- **Best for**: Photographs, complex images with many colors
- **Compression**: Lossy
- **Transparency**: No
- **File size**: Smaller, adjustable with quality parameter
- **Quality**: 1-100 scale (recommended: 85-95 for good balance)
- **Note**: Cannot save images with transparency (RGBA mode)

### Common Use Cases
- PNG → JPEG: Reduce file size for photos (but lose transparency)
- JPEG → PNG: Preserve quality for further editing
- Any → PNG: Keep transparency or avoid compression artifacts

## Resize Guidelines

### Maintain Aspect Ratio
- **When to use**: Almost always for photographs and artwork
- **How it works**: Image is scaled proportionally to fit within target dimensions
- **Result**: May not be exactly target dimensions, but proportions preserved

### Ignore Aspect Ratio
- **When to use**: Specific dimension requirements, thumbnails, icons
- **How it works**: Image is stretched/compressed to exact dimensions
- **Result**: Exact target dimensions, but may distort image

### Best Practices
- Always prefer maintaining aspect ratio unless specific dimensions required
- For web: common widths are 1920, 1280, 800, 600, 400
- For thumbnails: 150x150, 200x200, 300x300

## Rotation

### Common Angles
- **90°**: Quarter turn clockwise
- **-90° or 270°**: Quarter turn counter-clockwise
- **180°**: Half turn (upside down)

### Notes
- Rotation uses `expand=True` to ensure no cropping
- Image dimensions will change after rotation (except 180°)
- Any angle is supported, but non-90° increments may introduce slight quality loss

## Cropping

### Coordinate System
- Origin (0, 0) is top-left corner
- Format: (left, top, right, bottom)
- All coordinates are in pixels

### Example
For a 1000x800 image:
- Crop center square: (250, 100, 750, 600)
- Crop left half: (0, 0, 500, 800)
- Crop top half: (0, 0, 1000, 400)

## Flipping

### Horizontal Flip
- Mirror image left-to-right
- Common for selfies or artistic effect

### Vertical Flip
- Mirror image top-to-bottom  
- Less common, creates upside-down effect

## Workflow Tips

1. **Order matters**: For best results, perform operations in this order:
   - Crop
   - Resize
   - Rotate/Flip
   - Color adjustments (brightness, contrast, saturation)

2. **Check dimensions first**: Use `get_image_info.py` to check current size before operations

3. **Preserve originals**: Always save to a new filename to keep original

4. **Batch operations**: For multiple adjustments, can chain operations or apply multiple in sequence

5. **Format conversion**: Be aware that JPEG cannot handle transparency
