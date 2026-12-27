import json
import sys
import os
import argparse
import textwrap
from xml.sax.saxutils import escape as xml_escape

def load_json(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def generate_svg(event_data, colors):
    # STRICT COLOR COMPLIANCE
    brand = colors.get('brand', {})
    neutrals = brand.get('neutrals', {})
    primary = brand.get('primary', {})

    # The config STRICTLY forbids dark backgrounds. Allowed: pure_white, light_gray
    bg_color = neutrals.get('light_gray', '#F5F7FA')
    navy = primary.get('elastic_navy', '#0B1F3A')
    teal = primary.get('elastic_teal', '#00BFB3')
    yellow = primary.get('elastic_yellow', '#FEC514')
    pink = primary.get('elastic_pink', '#F04E98')
    blue = primary.get('elastic_blue', '#2563EB')
    white = neutrals.get('pure_white', '#FFFFFF')
    black = neutrals.get('black', '#111827')
    dark_gray = neutrals.get('dark_gray', '#475569')

    title = xml_escape(str(event_data.get('title', 'Elastic Meetup')))
    date = xml_escape(str(event_data.get('date', 'TBD')))
    time = xml_escape(str(event_data.get('time', 'TBD')))
    venue = xml_escape(str(event_data.get('venue', 'Elastic HQ')))
    city = xml_escape(str(event_data.get('city', 'Global')))
    user_group = xml_escape(str(event_data.get('user_group', 'Elastic User Group')))

    # Manual SVG Text Wrapping for PERFECT rendering across all tools (Figma, Canva, Image Viewers)
    # foreignObject is notoriously buggy outside of web browsers.
    wrapped_title_lines = textwrap.wrap(title, width=18)
    title_svg = ""
    start_y = 300
    line_height = 90
    
    for i, line in enumerate(wrapped_title_lines):
        # We use strict brand colors
        title_svg += f'<text x="80" y="{start_y + (i * line_height)}" font-family="Inter, sans-serif" font-weight="900" font-size="96" fill="{navy}" letter-spacing="-2">{line}</text>\n'

    # Shift subsequent elements based on title height
    title_height_offset = len(wrapped_title_lines) * line_height
    grid_y = start_y + title_height_offset + 40
    cta_y = grid_y + 240

    # PURE SVG (No foreignObject) ensures infinite scalability and perfect rendering everywhere
    svg_template = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1080" width="1080" height="1080">
    <!-- strict background -->
    <rect width="1080" height="1080" fill="{bg_color}" />

    <!-- Grid / Texture (Strict Colors) -->
    <line x1="0" y1="120" x2="1080" y2="120" stroke="{dark_gray}" stroke-width="2" stroke-dasharray="8 8" opacity="0.2" />
    <line x1="0" y1="{grid_y - 20}" x2="1080" y2="{grid_y - 20}" stroke="{dark_gray}" stroke-width="2" stroke-dasharray="8 8" opacity="0.2" />

    <!-- User Group Label -->
    <rect x="80" y="80" width="540" height="56" fill="{navy}" />
    <rect x="74" y="74" width="540" height="56" fill="{teal}" stroke="{black}" stroke-width="4" />
    <text x="100" y="112" font-family="Inter, sans-serif" font-weight="800" font-size="20" fill="{black}" letter-spacing="2" text-transform="uppercase">{user_group}</text>

    <!-- Wrapped Title -->
    {title_svg}

    <!-- Neo Brutalist Info Cards -->
    <!-- Date/Time Shadow -->
    <rect x="88" y="{grid_y + 8}" width="420" height="160" fill="{black}" />
    <!-- Date/Time Card -->
    <rect x="80" y="{grid_y}" width="420" height="160" fill="{white}" stroke="{black}" stroke-width="4" />
    <text x="110" y="{grid_y + 40}" font-family="Inter, sans-serif" font-weight="800" font-size="18" fill="{pink}" letter-spacing="2" text-transform="uppercase">WHEN</text>
    <text x="110" y="{grid_y + 90}" font-family="Inter, sans-serif" font-weight="800" font-size="32" fill="{navy}">{date}</text>
    <text x="110" y="{grid_y + 130}" font-family="Inter, sans-serif" font-weight="600" font-size="24" fill="{black}">{time}</text>

    <!-- Venue Shadow -->
    <rect x="548" y="{grid_y + 8}" width="440" height="160" fill="{black}" />
    <!-- Venue Card -->
    <rect x="540" y="{grid_y}" width="440" height="160" fill="{white}" stroke="{black}" stroke-width="4" />
    <text x="570" y="{grid_y + 40}" font-family="Inter, sans-serif" font-weight="800" font-size="18" fill="{teal}" letter-spacing="2" text-transform="uppercase">WHERE</text>
    <text x="570" y="{grid_y + 90}" font-family="Inter, sans-serif" font-weight="800" font-size="32" fill="{navy}">{venue}</text>
    <text x="570" y="{grid_y + 130}" font-family="Inter, sans-serif" font-weight="600" font-size="24" fill="{black}">{city}</text>

    <!-- CTA Button -->
    <!-- Shadow -->
    <rect x="88" y="{cta_y + 8}" width="900" height="100" fill="{black}" />
    <!-- Main -->
    <rect x="80" y="{cta_y}" width="900" height="100" fill="{yellow}" stroke="{black}" stroke-width="4" />
    <text x="540" y="{cta_y + 64}" font-family="Inter, sans-serif" font-weight="900" font-size="36" fill="{black}" text-anchor="middle" letter-spacing="2" text-transform="uppercase">REGISTER NOW</text>

</svg>"""
    return svg_template

def main():
    if len(sys.argv) < 2:
        print("Usage: python render_svg.py <path_to_json_input>")
        sys.exit(1)

    input_file = sys.argv[1]
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    repo_root = os.path.dirname(script_dir)
    config_path = os.path.join(repo_root, 'config', 'colors.json')
    output_dir = os.path.join(repo_root, 'output')
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    try:
        colors = load_json(config_path)
    except Exception as e:
        print(f"Error loading colors.json: {e}")
        colors = {'brand': {'primary': {}}, 'neutrals': {}}

    try:
        event_data = load_json(input_file)
    except Exception as e:
        print(f"Error loading {input_file}: {e}")
        sys.exit(1)

    svg_content = generate_svg(event_data, colors)

    basename = os.path.basename(input_file).split('.')[0]
    out_path = os.path.join(output_dir, f"{basename}_perfect.svg")

    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(svg_content)

    print(f"Successfully generated perfect SVG poster: {out_path}")

if __name__ == "__main__":
    main()
