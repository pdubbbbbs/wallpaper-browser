"""
BluetoothDefense Premium Wallpaper Generator
Philip Wright's personal aesthetic - dark, minimal, security-focused
"""

import random
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

# BluetoothDefense brand colors
COLORS = {
    'primary': (0, 129, 242),       # #0081F2 - Electric blue
    'secondary': (26, 147, 254),     # #1A93FE
    'background': (22, 22, 24),      # #161618
    'bg_dark': (16, 16, 18),         # Darker variant
    'accent_glow': (0, 180, 255),    # Bright cyan glow
    'accent_dim': (0, 60, 120),      # Subtle blue
    'white': (218, 218, 218),        # #DADADA
}

def create_radial_gradient(img, center, max_radius, color_inner, color_outer, opacity=1.0):
    """Create smooth radial gradient."""
    draw = ImageDraw.Draw(img, 'RGBA')
    for r in range(max_radius, 0, -2):
        factor = r / max_radius
        color = tuple(int(color_inner[i] + (color_outer[i] - color_inner[i]) * factor) for i in range(3))
        alpha = int(255 * opacity * (1 - factor * 0.3))
        draw.ellipse([center[0]-r, center[1]-r, center[0]+r, center[1]+r], fill=(*color, alpha))

def draw_glowing_line(draw, points, color, width=2, glow_radius=8):
    """Draw a line with glow effect."""
    # Glow layers
    for i in range(glow_radius, 0, -2):
        alpha = int(30 * (1 - i/glow_radius))
        glow_color = (*color, alpha)
        draw.line(points, fill=glow_color, width=width + i*2)
    # Core line
    draw.line(points, fill=(*color, 200), width=width)

def draw_node(draw, x, y, size, color, glow=True):
    """Draw a network node with glow."""
    if glow:
        for i in range(size*3, size, -2):
            alpha = int(40 * (1 - i/(size*3)))
            draw.ellipse([x-i, y-i, x+i, y+i], fill=(*color, alpha))
    draw.ellipse([x-size, y-size, x+size, y+size], fill=(*color, 220))
    # Inner highlight
    inner = size // 2
    draw.ellipse([x-inner, y-inner, x+inner, y+inner], fill=(*COLORS['accent_glow'], 150))

def generate_constellation_network(draw, width, height):
    """Generate elegant constellation-style network."""
    # Create node clusters
    clusters = []
    for _ in range(5):
        cx = random.randint(width//6, width*5//6)
        cy = random.randint(height//4, height*3//4)
        clusters.append((cx, cy))

    nodes = []
    # Generate nodes around clusters
    for cx, cy in clusters:
        for _ in range(random.randint(8, 15)):
            angle = random.random() * math.pi * 2
            distance = random.randint(50, 300)
            x = int(cx + math.cos(angle) * distance)
            y = int(cy + math.sin(angle) * distance)
            if 0 < x < width and 0 < y < height:
                size = random.randint(2, 6)
                nodes.append((x, y, size))

    # Draw connections (longer range, more sparse)
    for i, (x1, y1, s1) in enumerate(nodes):
        connections = 0
        for x2, y2, s2 in nodes[i+1:]:
            if connections > 2:
                break
            distance = math.sqrt((x2-x1)**2 + (y2-y1)**2)
            if 100 < distance < 400 and random.random() > 0.6:
                # Gradient line
                steps = int(distance / 20)
                for j in range(steps):
                    t = j / steps
                    px1 = x1 + (x2-x1) * t
                    py1 = y1 + (y2-y1) * t
                    px2 = x1 + (x2-x1) * (t + 1/steps)
                    py2 = y1 + (y2-y1) * (t + 1/steps)
                    alpha = int(80 * (1 - abs(t - 0.5) * 2) * (1 - distance/400))
                    draw.line([(px1, py1), (px2, py2)], fill=(*COLORS['primary'], alpha), width=1)
                connections += 1

    # Draw nodes
    for x, y, size in nodes:
        draw_node(draw, x, y, size, COLORS['primary'])

def generate_grid_perspective(draw, width, height):
    """Generate perspective grid fading into distance."""
    vanishing_y = height // 3
    grid_lines = 40

    # Horizontal lines (perspective)
    for i in range(20):
        y = vanishing_y + int((height - vanishing_y) * (i / 20) ** 1.5)
        alpha = int(60 * (i / 20))
        draw.line([(0, y), (width, y)], fill=(*COLORS['accent_dim'], alpha), width=1)

    # Vertical lines (converging)
    for i in range(-grid_lines, grid_lines + 1):
        x_bottom = width//2 + i * (width // grid_lines)
        x_top = width//2 + i * 3
        alpha = int(40 * (1 - abs(i) / grid_lines))
        draw.line([(x_top, vanishing_y), (x_bottom, height)], fill=(*COLORS['accent_dim'], alpha), width=1)

def generate_floating_particles(draw, width, height, count=100):
    """Generate floating particle effect."""
    for _ in range(count):
        x = random.randint(0, width)
        y = random.randint(0, height)
        size = random.randint(1, 3)

        # Vary brightness based on "depth"
        depth = random.random()
        alpha = int(50 + 150 * depth)

        if depth > 0.8:
            # Bright foreground particles
            draw_node(draw, x, y, size, COLORS['accent_glow'], glow=True)
        else:
            # Dim background particles
            draw.ellipse([x-size, y-size, x+size, y+size],
                        fill=(*COLORS['primary'], alpha))

def generate_hextech_pattern(draw, width, height):
    """Generate subtle hexagonal tech pattern."""
    hex_size = 80
    for row in range(-1, height // int(hex_size * 1.5) + 2):
        for col in range(-1, width // int(hex_size * 1.73) + 2):
            offset = (row % 2) * hex_size * 0.866
            x = int(col * hex_size * 1.73 + offset)
            y = int(row * hex_size * 1.5)

            # Only draw some hexagons
            if random.random() > 0.7:
                points = []
                for i in range(6):
                    angle = math.pi / 3 * i + math.pi / 6
                    px = x + hex_size * 0.9 * math.cos(angle)
                    py = y + hex_size * 0.9 * math.sin(angle)
                    points.append((px, py))

                alpha = random.randint(15, 35)
                draw.polygon(points, outline=(*COLORS['primary'], alpha))

                # Occasionally fill
                if random.random() > 0.9:
                    draw.polygon(points, fill=(*COLORS['accent_dim'], 20))

def generate_scanlines(img, intensity=0.03):
    """Add subtle CRT scanline effect."""
    pixels = img.load()
    width, height = img.size

    for y in range(0, height, 2):
        for x in range(width):
            r, g, b = pixels[x, y][:3]
            factor = 1 - intensity
            pixels[x, y] = (int(r * factor), int(g * factor), int(b * factor))

def create_premium_wallpaper(width=5120, height=1440, seed=None):
    """Create premium BluetoothDefense wallpaper."""
    if seed:
        random.seed(seed)

    # Create base with dark gradient
    img = Image.new('RGBA', (width, height), COLORS['bg_dark'])
    draw = ImageDraw.Draw(img, 'RGBA')

    # Multiple subtle radial gradients for depth
    gradients = [
        (width // 3, height // 2, int(height * 1.2)),
        (width * 2 // 3, height // 2, int(height * 1.0)),
        (width // 2, height, int(height * 0.8)),
    ]

    for cx, cy, radius in gradients:
        create_radial_gradient(img, (cx, cy), radius,
                              COLORS['accent_dim'], COLORS['bg_dark'], opacity=0.4)

    # Layer 1: Perspective grid (very subtle)
    generate_grid_perspective(draw, width, height)

    # Layer 2: Hextech pattern
    generate_hextech_pattern(draw, width, height)

    # Layer 3: Background particles
    generate_floating_particles(draw, width, height, count=80)

    # Apply subtle blur to background layers
    img = img.filter(ImageFilter.GaussianBlur(radius=2))

    # Layer 4: Constellation network (sharp, on top)
    draw = ImageDraw.Draw(img, 'RGBA')
    generate_constellation_network(draw, width, height)

    # Layer 5: Foreground particles
    generate_floating_particles(draw, width, height, count=30)

    # Add vignette
    vignette = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    vignette_draw = ImageDraw.Draw(vignette, 'RGBA')
    max_dim = int(math.sqrt(width**2 + height**2))
    for r in range(max_dim, max_dim//3, -10):
        alpha = int(120 * (1 - r/max_dim))
        vignette_draw.ellipse([width//2-r, height//2-r, width//2+r, height//2+r],
                             fill=(0, 0, 0, alpha))
    img = Image.alpha_composite(img, vignette)

    # Convert to RGB
    final = Image.new('RGB', (width, height), COLORS['bg_dark'])
    final.paste(img, (0, 0), img)

    # Subtle scanlines
    generate_scanlines(final, intensity=0.02)

    # Slight contrast boost
    enhancer = ImageEnhance.Contrast(final)
    final = enhancer.enhance(1.1)

    return final

if __name__ == '__main__':
    import sys

    width = 5120
    height = 1440
    seed = None

    if len(sys.argv) > 1:
        width = int(sys.argv[1])
    if len(sys.argv) > 2:
        height = int(sys.argv[2])
    if len(sys.argv) > 3:
        seed = int(sys.argv[3])

    print(f"Generating premium BluetoothDefense wallpaper...")
    print(f"Resolution: {width}x{height}")
    print(f"Colors: Primary #0081F2, Background #161618")

    wallpaper = create_premium_wallpaper(width, height, seed)

    output_path = Path(__file__).parent / f"wallpaper_premium_{width}x{height}.jpg"
    wallpaper.save(output_path, 'JPEG', quality=95)

    print(f"\nSaved to: {output_path}")
    print("\nTip: Run with different seed for variations:")
    print(f"  python generate-premium.py {width} {height} 42")
