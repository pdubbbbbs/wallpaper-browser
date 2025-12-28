"""
BluetoothDefense Custom Wallpaper Generator
Creates abstract tech-inspired wallpapers with brand colors
"""

import random
import math
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFilter
    HAS_PIL = True
except ImportError:
    HAS_PIL = False
    print("Installing Pillow...")
    import subprocess
    subprocess.run(["pip", "install", "Pillow"], check=True)
    from PIL import Image, ImageDraw, ImageFilter

# BluetoothDefense brand colors
COLORS = {
    'primary': (0, 129, 242),      # #0081F2
    'secondary': (26, 147, 254),    # #1A93FE
    'background': (22, 22, 24),     # #161618
    'bg_secondary': (30, 30, 32),   # #1E1E20
    'accent_dim': (0, 80, 150),     # Darker blue
    'highlight': (60, 170, 255),    # Lighter blue
}

def hex_to_rgb(hex_color):
    """Convert hex color to RGB tuple."""
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

def blend_color(c1, c2, factor):
    """Blend two colors together."""
    return tuple(int(c1[i] + (c2[i] - c1[i]) * factor) for i in range(3))

def generate_network_nodes(draw, width, height, num_nodes=50):
    """Generate network node visualization."""
    nodes = []
    for _ in range(num_nodes):
        x = random.randint(0, width)
        y = random.randint(0, height)
        size = random.randint(2, 8)
        nodes.append((x, y, size))

    # Draw connections
    for i, (x1, y1, s1) in enumerate(nodes):
        for x2, y2, s2 in nodes[i+1:]:
            distance = math.sqrt((x2-x1)**2 + (y2-y1)**2)
            if distance < 300:
                opacity = int(255 * (1 - distance/300) * 0.3)
                color = (*COLORS['primary'], opacity)
                draw.line([(x1, y1), (x2, y2)], fill=color, width=1)

    # Draw nodes
    for x, y, size in nodes:
        glow_color = (*COLORS['secondary'], 100)
        draw.ellipse([x-size*2, y-size*2, x+size*2, y+size*2], fill=glow_color)
        draw.ellipse([x-size, y-size, x+size, y+size], fill=COLORS['primary'])

def generate_circuit_pattern(draw, width, height):
    """Generate circuit board traces."""
    for _ in range(30):
        x = random.randint(0, width)
        y = random.randint(0, height)

        # Draw trace
        points = [(x, y)]
        for _ in range(random.randint(3, 8)):
            direction = random.choice(['h', 'v'])
            length = random.randint(50, 200)
            if direction == 'h':
                x += random.choice([-1, 1]) * length
            else:
                y += random.choice([-1, 1]) * length
            x = max(0, min(width, x))
            y = max(0, min(height, y))
            points.append((x, y))

        color = blend_color(COLORS['primary'], COLORS['accent_dim'], random.random() * 0.5)
        opacity = random.randint(80, 180)
        draw.line(points, fill=(*color, opacity), width=random.randint(1, 3))

        # Add nodes at corners
        for px, py in points:
            if random.random() > 0.5:
                size = random.randint(3, 6)
                draw.ellipse([px-size, py-size, px+size, py+size],
                           fill=(*COLORS['secondary'], 150))

def generate_gradient_waves(img, draw, width, height):
    """Generate flowing gradient waves."""
    for y in range(height):
        # Create wave pattern
        wave_offset = math.sin(y * 0.005) * 100 + math.sin(y * 0.002) * 50

        for x in range(width):
            # Calculate color based on position and wave
            distance = math.sqrt((x - width/2 + wave_offset)**2 + (y - height/2)**2)
            max_dist = math.sqrt((width/2)**2 + (height/2)**2)
            factor = min(1, distance / max_dist)

            # Blend from primary to background
            if random.random() > 0.99:  # Add subtle noise
                color = blend_color(COLORS['secondary'], COLORS['background'], factor * 0.8)
                img.putpixel((x, y), color)

def generate_hex_grid(draw, width, height):
    """Generate hexagonal grid pattern."""
    hex_size = 60
    for row in range(0, height + hex_size * 2, int(hex_size * 1.5)):
        offset = (row // int(hex_size * 1.5)) % 2 * hex_size
        for col in range(-hex_size, width + hex_size * 2, int(hex_size * 1.73)):
            x = col + offset
            y = row

            # Draw hexagon
            points = []
            for i in range(6):
                angle = math.pi / 3 * i + math.pi / 6
                px = x + hex_size * 0.8 * math.cos(angle)
                py = y + hex_size * 0.8 * math.sin(angle)
                points.append((px, py))

            opacity = random.randint(20, 60)
            draw.polygon(points, outline=(*COLORS['primary'], opacity))

            # Random fill for some hexagons
            if random.random() > 0.85:
                fill_opacity = random.randint(10, 40)
                draw.polygon(points, fill=(*COLORS['secondary'], fill_opacity))

def generate_data_streams(draw, width, height):
    """Generate vertical data stream effect."""
    stream_count = width // 30
    for i in range(stream_count):
        x = i * 30 + random.randint(-10, 10)
        speed = random.random()

        # Draw stream segments
        y = random.randint(0, height)
        for _ in range(random.randint(5, 20)):
            length = random.randint(10, 50)
            opacity = int(100 + 100 * speed)
            color = blend_color(COLORS['primary'], COLORS['highlight'], speed)
            draw.line([(x, y), (x, y + length)], fill=(*color, opacity), width=2)
            y += length + random.randint(5, 30)
            if y > height:
                break

def create_wallpaper(width=5120, height=1440, style='abstract', output_path=None):
    """
    Create a custom wallpaper.

    Args:
        width: Image width (default 5120 for dual 1440p)
        height: Image height
        style: 'abstract', 'network', 'circuit', 'hex', 'streams', or 'combined'
        output_path: Where to save the image
    """
    # Create base image with gradient background
    img = Image.new('RGBA', (width, height), COLORS['background'])
    draw = ImageDraw.Draw(img, 'RGBA')

    # Add radial gradient background
    center_x, center_y = width // 2, height // 2
    max_radius = int(math.sqrt(width**2 + height**2) / 2)

    for radius in range(max_radius, 0, -20):
        factor = radius / max_radius
        color = blend_color(COLORS['primary'], COLORS['background'], factor * 0.9)
        opacity = int(80 * (1 - factor * 0.5))
        draw.ellipse([center_x - radius, center_y - radius,
                      center_x + radius, center_y + radius],
                    fill=(*color, opacity))

    # Apply selected style
    if style == 'network' or style == 'combined':
        generate_network_nodes(draw, width, height, num_nodes=80)

    if style == 'circuit' or style == 'combined':
        generate_circuit_pattern(draw, width, height)

    if style == 'hex' or style == 'combined':
        generate_hex_grid(draw, width, height)

    if style == 'streams' or style == 'combined':
        generate_data_streams(draw, width, height)

    if style == 'abstract':
        generate_network_nodes(draw, width, height, num_nodes=40)
        generate_hex_grid(draw, width, height)

    # Apply slight blur for glow effect
    img = img.filter(ImageFilter.GaussianBlur(radius=1))

    # Re-add sharp elements on top
    draw = ImageDraw.Draw(img, 'RGBA')
    generate_network_nodes(draw, width, height, num_nodes=20)

    # Convert to RGB for saving as JPG
    final = Image.new('RGB', (width, height), COLORS['background'])
    final.paste(img, (0, 0), img)

    # Save
    if output_path is None:
        output_path = Path(__file__).parent / f"wallpaper_{style}_{width}x{height}.jpg"

    final.save(output_path, 'JPEG', quality=95)
    print(f"Wallpaper saved to: {output_path}")
    return output_path

if __name__ == '__main__':
    import sys

    # Parse arguments
    width = 5120
    height = 1440
    style = 'combined'

    if len(sys.argv) > 1:
        style = sys.argv[1]
    if len(sys.argv) > 2:
        width = int(sys.argv[2])
    if len(sys.argv) > 3:
        height = int(sys.argv[3])

    print(f"Generating {style} wallpaper at {width}x{height}...")
    print(f"Using BluetoothDefense colors: Primary {COLORS['primary']}")

    output = create_wallpaper(width, height, style)
    print(f"\nDone! Open the wallpaper at: {output}")
    print("\nAvailable styles: abstract, network, circuit, hex, streams, combined")
