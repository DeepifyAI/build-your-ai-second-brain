#!/usr/bin/env python3
"""
Render Mermaid diagrams to PNG using Kroki API
(mmdc/puppeteer doesn't work on ARM64, so we use Kroki's cloud service)
"""

import os
import sys
import base64
import zlib
import requests
from pathlib import Path

def encode_diagram(source):
    """Encode diagram source for Kroki API"""
    compressed = zlib.compress(source.encode('utf-8'), 9)
    return base64.urlsafe_b64encode(compressed).decode('ascii')

def render_mermaid_to_png(mmd_file, output_file):
    """Render a Mermaid file to PNG using Kroki"""
    print(f"Rendering {mmd_file.name}...")
    
    # Read source
    with open(mmd_file, 'r') as f:
        source = f.read()
    
    # Encode for Kroki
    encoded = encode_diagram(source)
    
    # Request PNG from Kroki
    url = f"https://kroki.io/mermaid/png/{encoded}"
    
    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        
        # Write PNG
        with open(output_file, 'wb') as f:
            f.write(response.content)
        
        print(f"✅ Created {output_file}")
        return True
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Failed to render {mmd_file.name}: {e}")
        return False

def main():
    # Paths
    script_dir = Path(__file__).parent
    mermaid_dir = script_dir / 'mermaid'
    png_dir = script_dir / 'png'
    
    # Create output directory
    png_dir.mkdir(exist_ok=True)
    
    # Find all .mmd files
    mmd_files = sorted(mermaid_dir.glob('*.mmd'))
    
    if not mmd_files:
        print("No .mmd files found in mermaid/")
        return 1
    
    print(f"Found {len(mmd_files)} Mermaid diagrams to render\n")
    
    # Render each
    success_count = 0
    for mmd_file in mmd_files:
        output_file = png_dir / mmd_file.with_suffix('.png').name
        if render_mermaid_to_png(mmd_file, output_file):
            success_count += 1
    
    print(f"\n✅ Rendered {success_count}/{len(mmd_files)} diagrams successfully")
    
    if success_count < len(mmd_files):
        print(f"⚠️  {len(mmd_files) - success_count} diagrams failed")
        return 1
    
    return 0

if __name__ == '__main__':
    sys.exit(main())
