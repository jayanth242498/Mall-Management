import os
import re
from PIL import Image, ImageDraw, ImageFont

# Set up paths
ASSETS_DIR = "/Users/jayanth2498/MallManagementProject/report_assets"
os.makedirs(ASSETS_DIR, exist_ok=True)

FONT_PATH = "/System/Library/Fonts/Menlo.ttc"
BOLD_FONT_PATH = "/System/Library/Fonts/Menlo.ttc"

FONT_SIZE = 14
LINE_HEIGHT = 22
GUTTER_WIDTH = 48
TAB_HEIGHT = 28
PADDING_X = 14
PADDING_Y = 10

code_font = ImageFont.truetype(FONT_PATH, FONT_SIZE)
gutter_font = ImageFont.truetype(FONT_PATH, 12)
tab_font = ImageFont.truetype(FONT_PATH, 12)

# Syntax highlighting colors (Eclipse Classic style)
COLOR_KEYWORD = (127, 0, 85)     # #7F0055 Dark magenta/purple
COLOR_STRING = (42, 0, 255)      # #2A00FF Blue
COLOR_COMMENT = (63, 127, 95)    # #3F7F5F Green
COLOR_ANNOTATION = (100, 100, 100) # #646464 Gray
COLOR_NUMBER = (0, 0, 0)
COLOR_TEXT = (0, 0, 0)
COLOR_GUTTER_TEXT = (140, 140, 140)
COLOR_GUTTER_BG = (248, 248, 248)
COLOR_BORDER = (180, 180, 180)
COLOR_TAB_BG = (235, 235, 235)
COLOR_TAB_ACTIVE = (255, 255, 255)
COLOR_HIGHLIGHT_BOX = (220, 50, 50) # Red callout box

JAVA_KEYWORDS = {
    "abstract", "assert", "boolean", "break", "byte", "case", "catch", "char", "class", "const",
    "continue", "default", "do", "double", "else", "enum", "extends", "final", "finally", "float",
    "for", "goto", "if", "implements", "import", "instanceof", "int", "interface", "long", "native",
    "new", "package", "permits", "private", "protected", "public", "record", "return", "sealed", "short",
    "static", "strictfp", "super", "switch", "synchronized", "this", "throw", "throws", "transient",
    "try", "void", "volatile", "while", "var", "when", "true", "false", "null"
}

def tokenize_line(line):
    tokens = []
    i = 0
    n = len(line)
    
    # Check for comment
    comment_idx = line.find("//")
    if comment_idx != -1:
        code_part = line[:comment_idx]
        comment_part = line[comment_idx:]
    else:
        code_part = line
        comment_part = None

    # Tokenize code part
    token_pattern = re.compile(r'(@\w+|\"[^\"]*\"|\b\w+\b|[^\w\s]|\s+)')
    for match in token_pattern.finditer(code_part):
        val = match.group()
        if val.startswith("@"):
            tokens.append((val, COLOR_ANNOTATION))
        elif val.startswith('"'):
            tokens.append((val, COLOR_STRING))
        elif val in JAVA_KEYWORDS:
            tokens.append((val, COLOR_KEYWORD))
        elif val.isdigit():
            tokens.append((val, COLOR_NUMBER))
        else:
            tokens.append((val, COLOR_TEXT))
            
    if comment_part:
        tokens.append((comment_part, COLOR_COMMENT))
        
    return tokens

def render_code_snippet(filename, start_line, lines, highlight_lines=None, out_filename="out.png"):
    num_lines = len(lines)
    
    # Calculate dimensions
    max_line_len = max(len(l) for l in lines) if lines else 40
    # Approx char width in Menlo 14 is 8.4 pixels
    content_width = max(int(max_line_len * 8.8) + 60, 580)
    img_width = GUTTER_WIDTH + content_width + PADDING_X
    img_height = TAB_HEIGHT + PADDING_Y * 2 + num_lines * LINE_HEIGHT

    img = Image.new("RGB", (img_width, img_height), (255, 255, 255))
    draw = ImageDraw.Draw(img)

    # 1. Draw top tab
    draw.rectangle([0, 0, img_width, TAB_HEIGHT], fill=COLOR_TAB_BG)
    draw.line([0, TAB_HEIGHT, img_width, TAB_HEIGHT], fill=COLOR_BORDER, width=1)
    
    tab_w = max(len(filename) * 8 + 45, 140)
    draw.rectangle([8, 4, 8 + tab_w, TAB_HEIGHT], fill=COLOR_TAB_ACTIVE)
    draw.line([8, 4, 8 + tab_w, 4], fill=(70, 130, 180), width=2) # Blue accent line on tab
    draw.line([8, 4, 8, TAB_HEIGHT], fill=COLOR_BORDER, width=1)
    draw.line([8 + tab_w, 4, 8 + tab_w, TAB_HEIGHT], fill=COLOR_BORDER, width=1)
    
    # Tab icon & text
    draw.rectangle([14, 10, 24, 20], fill=(65, 105, 225))
    draw.text((16, 9), "J", font=tab_font, fill=(255, 255, 255))
    draw.text((30, 9), filename, font=tab_font, fill=(50, 50, 50))
    draw.text((8 + tab_w - 14, 9), "×", font=tab_font, fill=(130, 130, 130))

    # 2. Draw gutter background
    draw.rectangle([0, TAB_HEIGHT + 1, GUTTER_WIDTH, img_height], fill=COLOR_GUTTER_BG)
    draw.line([GUTTER_WIDTH, TAB_HEIGHT + 1, GUTTER_WIDTH, img_height], fill=COLOR_BORDER, width=1)

    # 3. Draw lines and line numbers
    y = TAB_HEIGHT + PADDING_Y
    line_boxes = []

    for idx, raw_line in enumerate(lines):
        line_num = str(start_line + idx)
        
        # Line number in gutter
        draw.text((GUTTER_WIDTH - 24, y + 2), line_num, font=gutter_font, fill=COLOR_GUTTER_TEXT, anchor="rt")
        
        # Fold mark indicator for structural lines
        if any(raw_line.strip().startswith(kw) for kw in ["public", "class", "default", "case", "@Override", "while"]):
            draw.rectangle([6, y + 6, 14, y + 14], outline=(180, 180, 180), fill=(255, 255, 255))
            draw.line([8, y + 10, 12, y + 10], fill=(120, 120, 120), width=1)
            
        # Draw code tokens
        x = GUTTER_WIDTH + PADDING_X
        tokens = tokenize_line(raw_line)
        for val, color in tokens:
            draw.text((x, y + 2), val, font=code_font, fill=color)
            w = draw.textlength(val, font=code_font)
            x += w
            
        line_boxes.append((GUTTER_WIDTH + 8, y, x + 8, y + LINE_HEIGHT))
        y += LINE_HEIGHT

    # 4. Draw red highlight boxes if specified
    if highlight_lines:
        for hl in highlight_lines:
            # hl can be a single line index (0-based) or a range (start_idx, end_idx) or (start_idx, end_idx, x_start, x_end)
            if isinstance(hl, int):
                b = line_boxes[hl]
                draw.rectangle([b[0], b[1] - 1, b[2] + 10, b[3] + 1], outline=COLOR_HIGHLIGHT_BOX, width=2)
            elif len(hl) == 2:
                s, e = hl
                max_w = max(line_boxes[i][2] for i in range(s, e + 1))
                draw.rectangle([line_boxes[s][0], line_boxes[s][1] - 1, max_w + 10, line_boxes[e][3] + 1], outline=COLOR_HIGHLIGHT_BOX, width=2)
            elif len(hl) == 4:
                s, e, xs, xe = hl
                draw.rectangle([GUTTER_WIDTH + xs, line_boxes[s][1] - 1, GUTTER_WIDTH + xe, line_boxes[e][3] + 1], outline=COLOR_HIGHLIGHT_BOX, width=2)

    # 5. Outer border
    draw.rectangle([0, 0, img_width - 1, img_height - 1], outline=COLOR_BORDER, width=1)

    out_path = os.path.join(ASSETS_DIR, out_filename)
    img.save(out_path, "PNG")
    print(f"Saved: {out_filename}")
    return out_path

print("Renderer defined successfully.")
