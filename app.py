"""
Stace Designs - Embroidery File Generator
Web application for creating .PES files for Brother SE700
"""

from flask import Flask, render_template, request, send_file, jsonify
from flask_cors import CORS
import pyembroidery
import io
import os
import math

app = Flask(__name__)
CORS(app)

# Letter definitions - each letter is a series of stitch paths
# Coordinates are relative, scaled by letter_height
LETTER_PATHS = {
    'A': [
        [(0, 0), (0.5, 1), (1, 0)],  # Main shape
        [(0.2, 0.4), (0.8, 0.4)]      # Crossbar
    ],
    'B': [
        [(0, 0), (0, 1), (0.7, 1), (0.8, 0.9), (0.8, 0.6), (0.7, 0.5), (0, 0.5)],
        [(0, 0.5), (0.7, 0.5), (0.8, 0.4), (0.8, 0.1), (0.7, 0), (0, 0)]
    ],
    'C': [
        [(0.9, 0.2), (0.7, 0), (0.3, 0), (0.1, 0.2), (0, 0.4), (0, 0.6), (0.1, 0.8), (0.3, 1), (0.7, 1), (0.9, 0.8)]
    ],
    'D': [
        [(0, 0), (0, 1), (0.6, 1), (0.9, 0.8), (1, 0.5), (0.9, 0.2), (0.6, 0), (0, 0)]
    ],
    'E': [
        [(0.8, 0), (0, 0), (0, 0.5), (0.6, 0.5), (0, 0.5), (0, 1), (0.8, 1)]
    ],
    'F': [
        [(0, 0), (0, 1), (0.8, 1)],
        [(0, 0.5), (0.6, 0.5)]
    ],
    'G': [
        [(0.9, 0.8), (0.7, 1), (0.3, 1), (0.1, 0.8), (0, 0.5), (0.1, 0.2), (0.3, 0), (0.7, 0), (0.9, 0.2), (0.9, 0.5), (0.5, 0.5)]
    ],
    'H': [
        [(0, 0), (0, 1)],
        [(0, 0.5), (1, 0.5)],
        [(1, 0), (1, 1)]
    ],
    'I': [
        [(0.3, 0), (0.7, 0)],
        [(0.5, 0), (0.5, 1)],
        [(0.3, 1), (0.7, 1)]
    ],
    'J': [
        [(0.3, 1), (0.7, 1)],
        [(0.5, 1), (0.5, 0.2), (0.4, 0), (0.2, 0), (0.1, 0.2)]
    ],
    'K': [
        [(0, 0), (0, 1)],
        [(0.9, 1), (0, 0.4), (0.9, 0)]
    ],
    'L': [
        [(0, 1), (0, 0), (0.8, 0)]
    ],
    'M': [
        [(0, 0), (0, 1), (0.5, 0.5), (1, 1), (1, 0)]
    ],
    'N': [
        [(0, 0), (0, 1), (1, 0), (1, 1)]
    ],
    'O': [
        [(0.5, 0), (0.2, 0), (0, 0.2), (0, 0.8), (0.2, 1), (0.8, 1), (1, 0.8), (1, 0.2), (0.8, 0), (0.5, 0)]
    ],
    'P': [
        [(0, 0), (0, 1), (0.7, 1), (0.9, 0.8), (0.9, 0.6), (0.7, 0.4), (0, 0.4)]
    ],
    'Q': [
        [(0.5, 0), (0.2, 0), (0, 0.2), (0, 0.8), (0.2, 1), (0.8, 1), (1, 0.8), (1, 0.2), (0.8, 0), (0.5, 0)],
        [(0.6, 0.3), (1, -0.1)]
    ],
    'R': [
        [(0, 0), (0, 1), (0.7, 1), (0.9, 0.8), (0.9, 0.6), (0.7, 0.4), (0, 0.4)],
        [(0.5, 0.4), (0.9, 0)]
    ],
    'S': [
        [(0.9, 0.85), (0.7, 1), (0.3, 1), (0.1, 0.85), (0.1, 0.65), (0.3, 0.5), (0.7, 0.5), (0.9, 0.35), (0.9, 0.15), (0.7, 0), (0.3, 0), (0.1, 0.15)]
    ],
    'T': [
        [(0, 1), (1, 1)],
        [(0.5, 1), (0.5, 0)]
    ],
    'U': [
        [(0, 1), (0, 0.2), (0.2, 0), (0.8, 0), (1, 0.2), (1, 1)]
    ],
    'V': [
        [(0, 1), (0.5, 0), (1, 1)]
    ],
    'W': [
        [(0, 1), (0.25, 0), (0.5, 0.6), (0.75, 0), (1, 1)]
    ],
    'X': [
        [(0, 0), (1, 1)],
        [(0, 1), (1, 0)]
    ],
    'Y': [
        [(0, 1), (0.5, 0.5), (1, 1)],
        [(0.5, 0.5), (0.5, 0)]
    ],
    'Z': [
        [(0, 1), (1, 1), (0, 0), (1, 0)]
    ],
    '0': [
        [(0.5, 0), (0.2, 0), (0, 0.2), (0, 0.8), (0.2, 1), (0.8, 1), (1, 0.8), (1, 0.2), (0.8, 0), (0.5, 0)],
        [(0.2, 0.2), (0.8, 0.8)]
    ],
    '1': [
        [(0.3, 0.8), (0.5, 1), (0.5, 0)],
        [(0.2, 0), (0.8, 0)]
    ],
    '2': [
        [(0, 0.8), (0.2, 1), (0.8, 1), (1, 0.8), (1, 0.6), (0, 0), (1, 0)]
    ],
    '3': [
        [(0, 0.9), (0.3, 1), (0.7, 1), (0.9, 0.85), (0.9, 0.6), (0.7, 0.5), (0.4, 0.5), (0.7, 0.5), (0.9, 0.4), (0.9, 0.15), (0.7, 0), (0.3, 0), (0, 0.1)]
    ],
    '4': [
        [(0.7, 0), (0.7, 1), (0, 0.3), (1, 0.3)]
    ],
    '5': [
        [(0.9, 1), (0.1, 1), (0.1, 0.55), (0.6, 0.55), (0.9, 0.4), (0.9, 0.15), (0.6, 0), (0.1, 0), (0, 0.1)]
    ],
    '6': [
        [(0.8, 1), (0.4, 1), (0.1, 0.7), (0, 0.3), (0.1, 0.1), (0.4, 0), (0.7, 0), (0.9, 0.15), (0.9, 0.35), (0.7, 0.5), (0.4, 0.5), (0.1, 0.35)]
    ],
    '7': [
        [(0, 1), (1, 1), (0.4, 0)]
    ],
    '8': [
        [(0.5, 0.5), (0.2, 0.5), (0.1, 0.6), (0.1, 0.85), (0.3, 1), (0.7, 1), (0.9, 0.85), (0.9, 0.6), (0.8, 0.5), (0.5, 0.5), (0.2, 0.5), (0.1, 0.4), (0.1, 0.15), (0.3, 0), (0.7, 0), (0.9, 0.15), (0.9, 0.4), (0.8, 0.5), (0.5, 0.5)]
    ],
    '9': [
        [(0.2, 0), (0.6, 0), (0.9, 0.3), (1, 0.7), (0.9, 0.9), (0.6, 1), (0.3, 1), (0.1, 0.85), (0.1, 0.65), (0.3, 0.5), (0.6, 0.5), (0.9, 0.65)]
    ],
    ' ': [],  # Space - no stitches
    '.': [
        [(0.4, 0), (0.6, 0), (0.6, 0.15), (0.4, 0.15), (0.4, 0)]
    ],
    '-': [
        [(0.2, 0.5), (0.8, 0.5)]
    ],
    '&': [
        [(0.9, 0.2), (0.5, 0), (0.2, 0), (0.1, 0.15), (0.1, 0.35), (0.3, 0.5), (0.7, 0.8), (0.7, 0.9), (0.5, 1), (0.3, 1), (0.1, 0.8), (0.9, 0)]
    ],
    '!': [
        [(0.5, 1), (0.5, 0.3)],
        [(0.4, 0), (0.6, 0), (0.6, 0.15), (0.4, 0.15), (0.4, 0)]
    ],
    '?': [
        [(0.1, 0.8), (0.3, 1), (0.7, 1), (0.9, 0.8), (0.9, 0.6), (0.5, 0.4), (0.5, 0.25)],
        [(0.4, 0), (0.6, 0), (0.6, 0.12), (0.4, 0.12), (0.4, 0)]
    ],
    "'": [
        [(0.5, 1), (0.5, 0.75)]
    ],
    ':': [
        [(0.4, 0.7), (0.6, 0.7), (0.6, 0.85), (0.4, 0.85), (0.4, 0.7)],
        [(0.4, 0.15), (0.6, 0.15), (0.6, 0.3), (0.4, 0.3), (0.4, 0.15)]
    ],
    '#': [
        [(0.3, 0), (0.3, 1)],
        [(0.7, 0), (0.7, 1)],
        [(0, 0.35), (1, 0.35)],
        [(0, 0.65), (1, 0.65)]
    ],
    '@': [
        [(0.7, 0.4), (0.6, 0.3), (0.4, 0.3), (0.35, 0.45), (0.35, 0.6), (0.45, 0.7), (0.6, 0.7), (0.7, 0.6), (0.7, 0.3), (0.8, 0.2), (0.9, 0.3), (0.95, 0.5), (0.9, 0.8), (0.7, 1), (0.3, 1), (0.1, 0.8), (0, 0.5), (0.1, 0.2), (0.3, 0), (0.7, 0), (0.9, 0.1)]
    ],
}

def create_satin_stitch_line(pattern, x1, y1, x2, y2, width=3, density=0.4):
    """Create satin stitches along a line for better fill"""
    length = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    if length == 0:
        return
    
    # Direction vector
    dx = (x2 - x1) / length
    dy = (y2 - y1) / length
    
    # Perpendicular vector for width
    px = -dy * width / 2
    py = dx * width / 2
    
    # Number of stitches based on density
    num_stitches = max(int(length / density), 2)
    
    for i in range(num_stitches):
        t = i / (num_stitches - 1) if num_stitches > 1 else 0
        cx = x1 + (x2 - x1) * t
        cy = y1 + (y2 - y1) * t
        
        # Alternate sides for satin effect
        if i % 2 == 0:
            pattern.add_stitch_absolute(pyembroidery.STITCH, int(cx + px), int(cy + py))
            pattern.add_stitch_absolute(pyembroidery.STITCH, int(cx - px), int(cy - py))
        else:
            pattern.add_stitch_absolute(pyembroidery.STITCH, int(cx - px), int(cy - py))
            pattern.add_stitch_absolute(pyembroidery.STITCH, int(cx + px), int(cy + py))

def create_running_stitch_line(pattern, x1, y1, x2, y2, stitch_length=10):
    """Create simple running stitches along a line"""
    length = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    if length == 0:
        return
    
    num_stitches = max(int(length / stitch_length), 1)
    
    for i in range(num_stitches + 1):
        t = i / num_stitches if num_stitches > 0 else 0
        x = x1 + (x2 - x1) * t
        y = y1 + (y2 - y1) * t
        pattern.add_stitch_absolute(pyembroidery.STITCH, int(x), int(y))

def generate_letter(pattern, letter, start_x, start_y, height, stitch_type='satin'):
    """Generate stitches for a single letter"""
    letter = letter.upper()
    
    if letter not in LETTER_PATHS:
        return 0  # Skip unknown characters
    
    paths = LETTER_PATHS[letter]
    
    if not paths:  # Space character
        return height * 0.4  # Return width for spacing
    
    width_ratio = 0.8  # Width relative to height
    letter_width = height * width_ratio
    
    for path_idx, path in enumerate(paths):
        if not path:
            continue
            
        # Move to start of path
        first_point = path[0]
        sx = start_x + first_point[0] * letter_width
        sy = start_y + (1 - first_point[1]) * height  # Flip Y
        pattern.add_stitch_absolute(pyembroidery.JUMP, int(sx), int(sy))
        
        # Draw path segments
        for i in range(len(path) - 1):
            x1 = start_x + path[i][0] * letter_width
            y1 = start_y + (1 - path[i][1]) * height
            x2 = start_x + path[i + 1][0] * letter_width
            y2 = start_y + (1 - path[i + 1][1]) * height
            
            if stitch_type == 'satin':
                create_satin_stitch_line(pattern, x1, y1, x2, y2, width=height * 0.08, density=height * 0.02)
            else:
                create_running_stitch_line(pattern, x1, y1, x2, y2, stitch_length=height * 0.05)
    
    return letter_width

def generate_embroidery(text, letter_height_mm=15, stitch_type='satin', thread_color='FF0000'):
    """Generate embroidery pattern from text"""
    pattern = pyembroidery.EmbPattern()
    
    # Add thread color
    pattern.add_thread({
        'hex': thread_color,
        'name': 'Thread',
        'brand': 'Brother'
    })
    
    # Convert mm to embroidery units (10 units = 1mm)
    letter_height = letter_height_mm * 10
    spacing = letter_height * 0.2  # Space between letters
    
    # Starting position (centered roughly)
    current_x = 100
    current_y = 100
    
    # Generate each letter
    for char in text.upper():
        if char in LETTER_PATHS:
            width = generate_letter(pattern, char, current_x, current_y, letter_height, stitch_type)
            current_x += width + spacing
        elif char == ' ':
            current_x += letter_height * 0.5  # Space width
    
    # End pattern
    pattern.add_stitch_absolute(pyembroidery.END, 0, 0)
    
    return pattern

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    try:
        data = request.get_json()
        text = data.get('text', '').strip()
        size = int(data.get('size', 15))
        stitch_type = data.get('stitch_type', 'satin')
        color = data.get('color', 'FF0000').replace('#', '')
        
        if not text:
            return jsonify({'error': 'No text provided'}), 400
        
        if len(text) > 20:
            return jsonify({'error': 'Text too long (max 20 characters)'}), 400
        
        # Validate size
        size = max(5, min(50, size))
        
        # Generate pattern
        pattern = generate_embroidery(text, letter_height_mm=size, stitch_type=stitch_type, thread_color=color)
        
        # Create filename
        safe_text = ''.join(c for c in text if c.isalnum() or c in ' -_')[:15]
        filename = f"{safe_text}.pes"
        
        # Write to temp file (pyembroidery requires file path)
        import tempfile
        with tempfile.NamedTemporaryFile(suffix='.pes', delete=False) as tmp:
            tmp_path = tmp.name
        
        pyembroidery.write(pattern, tmp_path)
        
        # Read back and send
        with open(tmp_path, 'rb') as f:
            buffer = io.BytesIO(f.read())
        
        # Clean up temp file
        os.unlink(tmp_path)
        
        buffer.seek(0)
        return send_file(
            buffer,
            mimetype='application/octet-stream',
            as_attachment=True,
            download_name=filename
        )
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/preview', methods=['POST'])
def preview():
    """Generate preview data for the design"""
    try:
        data = request.get_json()
        text = data.get('text', '').strip()
        size = int(data.get('size', 15))
        
        if not text:
            return jsonify({'error': 'No text provided'}), 400
        
        # Calculate approximate dimensions
        letter_height = size
        letter_width = size * 0.8
        spacing = size * 0.2
        
        total_width = 0
        for char in text.upper():
            if char == ' ':
                total_width += size * 0.5
            elif char in LETTER_PATHS:
                total_width += letter_width + spacing
        
        # Estimate stitch count
        stitch_count = len(text) * size * 20  # Rough estimate
        
        return jsonify({
            'width_mm': round(total_width, 1),
            'height_mm': letter_height,
            'stitch_count': int(stitch_count),
            'characters': len(text)
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health')
def health():
    return jsonify({'status': 'healthy', 'app': 'Stace Designs'})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
