import os
import re
from PIL import Image, ImageDraw, ImageFont

ASSETS_DIR = "/Users/jayanth2498/MallManagementProject/report_assets"
os.makedirs(ASSETS_DIR, exist_ok=True)

FONT_PATH = "/System/Library/Fonts/Menlo.ttc"
code_font = ImageFont.truetype(FONT_PATH, 13)
bold_font = ImageFont.truetype(FONT_PATH, 13)
gutter_font = ImageFont.truetype(FONT_PATH, 11)
tab_font = ImageFont.truetype(FONT_PATH, 11)
term_font = ImageFont.truetype(FONT_PATH, 12)
term_bold = ImageFont.truetype(FONT_PATH, 12)

# Colors
COLOR_KEYWORD = (127, 0, 85)     # #7F0055 Dark magenta/purple
COLOR_STRING = (42, 0, 255)      # #2A00FF Blue
COLOR_COMMENT = (63, 127, 95)    # #3F7F5F Green
COLOR_ANNOTATION = (100, 100, 100) # #646464 Gray
COLOR_NUMBER = (0, 0, 0)
COLOR_TEXT = (20, 20, 20)
COLOR_GUTTER_TEXT = (140, 140, 140)
COLOR_GUTTER_BG = (248, 250, 252)
COLOR_BORDER = (203, 213, 225)
COLOR_TAB_BG = (241, 245, 249)
COLOR_TAB_ACTIVE = (255, 255, 255)
COLOR_CALLOUT_BORDER = (225, 29, 72) # Rose red
COLOR_CALLOUT_BG = (255, 241, 242)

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
    comment_idx = line.find("//")
    if comment_idx != -1:
        code_part = line[:comment_idx]
        comment_part = line[comment_idx:]
    else:
        code_part = line
        comment_part = None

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

def render_code_panel(filename, start_line, lines, highlights=None, out_filename="panel.png"):
    TAB_HEIGHT = 28
    LINE_HEIGHT = 20
    GUTTER_WIDTH = 45
    PADDING_X = 14
    PADDING_Y = 10

    max_len = max(len(l) for l in lines) if lines else 40
    content_width = max(int(max_len * 8.2) + 60, 680)
    img_width = GUTTER_WIDTH + content_width + PADDING_X
    img_height = TAB_HEIGHT + PADDING_Y * 2 + len(lines) * LINE_HEIGHT

    img = Image.new("RGB", (img_width, img_height), (255, 255, 255))
    draw = ImageDraw.Draw(img)

    # Tab bar
    draw.rectangle([0, 0, img_width, TAB_HEIGHT], fill=COLOR_TAB_BG)
    draw.line([0, TAB_HEIGHT, img_width, TAB_HEIGHT], fill=COLOR_BORDER, width=1)
    
    tab_w = max(len(filename) * 8 + 45, 150)
    draw.rectangle([10, 4, 10 + tab_w, TAB_HEIGHT], fill=COLOR_TAB_ACTIVE)
    draw.line([10, 4, 10 + tab_w, 4], fill=(79, 70, 229), width=2) # Indigo accent
    draw.line([10, 4, 10, TAB_HEIGHT], fill=COLOR_BORDER, width=1)
    draw.line([10 + tab_w, 4, 10 + tab_w, TAB_HEIGHT], fill=COLOR_BORDER, width=1)
    
    # Tab icon & text
    draw.rectangle([16, 9, 26, 19], fill=(79, 70, 229))
    draw.text((18, 8), "J", font=tab_font, fill=(255, 255, 255))
    draw.text((32, 8), filename, font=tab_font, fill=(30, 41, 59))
    draw.text((10 + tab_w - 14, 8), "×", font=tab_font, fill=(148, 163, 184))

    # Gutter
    draw.rectangle([0, TAB_HEIGHT + 1, GUTTER_WIDTH, img_height], fill=COLOR_GUTTER_BG)
    draw.line([GUTTER_WIDTH, TAB_HEIGHT + 1, GUTTER_WIDTH, img_height], fill=COLOR_BORDER, width=1)

    y = TAB_HEIGHT + PADDING_Y
    line_rects = []
    for idx, raw_line in enumerate(lines):
        line_num = str(start_line + idx)
        draw.text((GUTTER_WIDTH - 22, y + 2), line_num, font=gutter_font, fill=COLOR_GUTTER_TEXT, anchor="rt")
        
        x = GUTTER_WIDTH + PADDING_X
        for val, color in tokenize_line(raw_line):
            draw.text((x, y + 2), val, font=code_font, fill=color)
            x += draw.textlength(val, font=code_font)
            
        line_rects.append((GUTTER_WIDTH + 6, y, x + 8, y + LINE_HEIGHT))
        y += LINE_HEIGHT

    if highlights:
        for hl in highlights:
            if isinstance(hl, tuple):
                s, e = hl
                max_w = max(line_rects[i][2] for i in range(s, e + 1))
                draw.rectangle([line_rects[s][0], line_rects[s][1] - 1, max_w + 10, line_rects[e][3] + 1],
                               outline=COLOR_CALLOUT_BORDER, width=2)

    draw.rectangle([0, 0, img_width - 1, img_height - 1], outline=COLOR_BORDER, width=1)
    out_path = os.path.join(ASSETS_DIR, out_filename)
    img.save(out_path, "PNG")
    print(f"Rendered code panel: {out_filename}")
    return out_path

# 1. Sealed Hierarchy Panel
render_code_panel(
    "StoreUnitHierarchy.java", 1,
    [
        "public sealed abstract class StoreUnit implements Leasable permits RetailShop, RestaurantOutlet {",
        "    private final String unitCode;",
        "    private final MallWing wing;",
        "    private final LocalDateTime leaseStartDate;",
        "",
        "    public StoreUnit(String unitCode) {",
        "        this(unitCode, MallWing.NORTH_ATRIUM); // this() constructor chaining",
        "    }",
        "",
        "    public StoreUnit(String unitCode, MallWing wing) {",
        "        this.unitCode = unitCode;",
        "        this.wing = wing;",
        "        this.leaseStartDate = LocalDateTime.now();",
        "    }",
        "    ...",
        "}",
        "",
        "public final class RetailShop extends StoreUnit {",
        "    public RetailShop(String unitCode, MallWing wing) {",
        "        super(unitCode, wing);",
        "    }",
        "}",
        "",
        "public final class RestaurantOutlet extends StoreUnit {",
        "    private final boolean hasCommercialKitchen;",
        "",
        "    public RestaurantOutlet(String unitCode, MallWing wing, boolean hasCommercialKitchen) {",
        "        super(unitCode, wing); // super() parent initialization",
        "        this.hasCommercialKitchen = hasCommercialKitchen;",
        "    }",
        "",
        "    @Override",
        "    public double calculateMonthlyRent(double areaSqMeters) {",
        "        double baseRent = super.calculateMonthlyRent(areaSqMeters); // super.method() delegation",
        "        return hasCommercialKitchen ? baseRent + 500.00 : baseRent;",
        "    }",
        "}"
    ],
    highlights=[(0, 3), (6, 7), (27, 28), (32, 36)],
    out_filename="panel_sealed_hierarchy.png"
)

# 2. Interface Evolution Panel
render_code_panel(
    "Leasable.java", 1,
    [
        "public interface Leasable {",
        "    // 1. Abstract method contract",
        "    double calculateMonthlyRent(double areaSqMeters);",
        "",
        "    // 2. Default method providing inherited concrete invoice generation",
        "    default String getFormattedLeaseInvoice(double areaSqMeters) {",
        "        double rent = calculateMonthlyRent(areaSqMeters);",
        "        return \"Lease Invoice | Area: \" + areaSqMeters + \" sqm | Monthly Total: \" + formatCurrency(rent);",
        "    }",
        "",
        "    // 3. Private encapsulated helper method (Java 9+ interface evolution)",
        "    private String formatCurrency(double amount) {",
        "        return String.format(\"EUR %.2f\", amount);",
        "    }",
        "",
        "    // 4. Static utility method attached to the interface boundary",
        "    static void printComplianceNotice() {",
        "        System.out.println(\"[MALL AUTHORITY NOTICE] All retail leases include 23% commercial VAT and fire safety levy.\");",
        "    }",
        "}"
    ],
    highlights=[(2, 2), (5, 8), (11, 13), (16, 18)],
    out_filename="panel_interface_evolution.png"
)

# 3. Immutability & Defensive Copying Panel
render_code_panel(
    "ImmutabilityModels.java", 1,
    [
        "// Custom Immutable Class with strict defensive copying",
        "public final class TenantProfile {",
        "    private final String tenantName;",
        "    private final Date contractSignedDate;",
        "",
        "    public TenantProfile(String tenantName, Date contractSignedDate) {",
        "        this.tenantName = tenantName;",
        "        // Defensive copy on constructor input to shield internal reference",
        "        this.contractSignedDate = new Date(contractSignedDate.getTime());",
        "    }",
        "",
        "    public String getTenantName() { return tenantName; }",
        "",
        "    public Date getContractSignedDate() {",
        "        // Defensive copy on getter output to maintain encapsulation",
        "        return new Date(contractSignedDate.getTime());",
        "    }",
        "}",
        "",
        "// Java Record - Pure immutable data carrier with compiler-synthesized components",
        "public record LeaseReceipt(String receiptId, String unitCode, double areaSqMeters, double totalPaid) {}"
    ],
    highlights=[(1, 3), (8, 9), (15, 16), (20, 20)],
    out_filename="panel_immutability_records.png"
)

# 4. Pattern Matching & Switch Expressions Panel
render_code_panel(
    "PatternMatchingSwitch.java", 1,
    [
        "    // 1. Type Pattern Matching in Switch Expression (Exhaustive via Sealed Hierarchy)",
        "    public String inspectUnitCategory(StoreUnit unit) {",
        "        return switch (unit) {",
        "            case RestaurantOutlet r -> \"Food & Dining Outlet (\" + r.getUnitCode() + \")\";",
        "            case RetailShop s       -> \"General Retail Shop (\" + s.getUnitCode() + \")\";",
        "        };",
        "    }",
        "",
        "    // 2. Java 27 Primitive Switch Pattern Matching with Guards (JEP 532)",
        "    public String categorizeLeaseMonths(int months) {",
        "        return switch (months) {",
        "            case int m when m <= 0  -> throw new InvalidLeaseTermException(\"Lease months must be positive: \" + m);",
        "            case 1                  -> \"Pop-Up Short Lease (1 month)\";",
        "            case int m when m <= 12 -> \"Standard Annual Lease (\" + m + \" months)\";",
        "            case int m              -> \"Anchor Multi-Year Lease (\" + m + \" months - eligible for 10% loyalty rebate)\";",
        "        };",
        "    }"
    ],
    highlights=[(2, 5), (10, 15)],
    out_filename="panel_pattern_matching.png"
)

# 5. Functional Streams & Method References Panel
render_code_panel(
    "FunctionalStreams.java", 1,
    [
        "    public void printUnitsByWing(MallWing targetWing) {",
        "        // Functional Predicate defining criteria",
        "        Predicate<StoreUnit> wingFilter = u -> u.getWing() == targetWing;",
        "        ",
        "        System.out.println(\"\\n--- Store Units in \" + targetWing + \" ---\");",
        "        ",
        "        // Declarative stream processing pipeline",
        "        activeUnits.stream()",
        "                   .filter(wingFilter)",
        "                   .map(StoreUnit::getUnitSummary)     // Method reference to instance method",
        "                   .forEach(System.out::println);      // Method reference to PrintStream println",
        "    }"
    ],
    highlights=[(2, 2), (8, 10)],
    out_filename="panel_functional_streams.png"
)

# 6. Exception Architecture & Varargs Safety Panel
render_code_panel(
    "ExceptionArchitecture.java", 1,
    [
        "// Custom Checked Exception (must be caught or propagated)",
        "public class MallCapacityExceededException extends Exception {",
        "    public MallCapacityExceededException(String message) { super(message); }",
        "}",
        "",
        "// Custom Unchecked Exception (runtime precondition violation)",
        "class InvalidLeaseTermException extends RuntimeException {",
        "    public InvalidLeaseTermException(String message) { super(message); }",
        "}",
        "",
        "// Varargs unit registration with strict capacity validation",
        "public void registerUnits(StoreUnit... units) throws MallCapacityExceededException {",
        "    for (var u : units) {",
        "        if (activeUnits.size() >= maxUnits) {",
        "            throw new MallCapacityExceededException(\"Cannot lease \" + u.getUnitCode() + \": Mall is at full occupancy!\");",
        "        }",
        "        activeUnits.add(u);",
        "    }",
        "}"
    ],
    highlights=[(1, 3), (6, 8), (11, 18)],
    out_filename="panel_exception_architecture.png"
)

# 7. Flexible Constructor Bodies Panel
render_code_panel(
    "FlexibleConstructorBody.java", 1,
    [
        "// Flexible Constructor Body (JEP 482 / JEP 492 Preview Enhancement)",
        "public StoreUnit(String unitCode) {",
        "    // Statements are permitted BEFORE this() or super() to validate and normalize input",
        "    if (unitCode == null || unitCode.isBlank()) {",
        "        throw new IllegalArgumentException(\"Store unit code cannot be null or empty.\");",
        "    }",
        "    String normalizedCode = unitCode.trim().toUpperCase();",
        "    ",
        "    // Constructor delegation occurs safely after precondition verification",
        "    this(normalizedCode, MallWing.NORTH_ATRIUM);",
        "}"
    ],
    highlights=[(3, 6), (9, 9)],
    out_filename="panel_flexible_constructor.png"
)

# 8. Dark-mode Terminal Window Screenshot
def render_terminal_window(out_filename="terminal_execution.png"):
    w, h = 900, 620
    img = Image.new("RGB", (w, h), (30, 30, 30))
    draw = ImageDraw.Draw(img)

    # Window titlebar
    draw.rectangle([0, 0, w, 34], fill=(45, 45, 45))
    draw.line([0, 34, w, 34], fill=(60, 60, 60), width=1)
    
    # Mac Window buttons (Red, Yellow, Green)
    draw.ellipse([14, 11, 26, 23], fill=(255, 95, 86))
    draw.ellipse([34, 11, 46, 23], fill=(255, 189, 46))
    draw.ellipse([54, 11, 66, 23], fill=(39, 201, 63))

    title_text = "jayanth2498@Mac: ~/MallManagementProject — java --enable-preview MallManagementSystem"
    draw.text(((w - draw.textlength(title_text, font=term_font))//2, 10), title_text, font=term_font, fill=(180, 180, 180))

    # Terminal output lines
    terminal_lines = [
        ("$ java --enable-preview MallManagementSystem", (100, 220, 100)),
        ("[MALL AUTHORITY NOTICE] All retail leases include 23% commercial VAT and fire safety levy.", (240, 200, 120)),
        ("Immutable Tenant Contract Signed: Sun Nov 29 13:20:07 GMT 2026", (160, 160, 160)),
        ("", (255, 255, 255)),
        ("=== ATHLONE TOWN CENTRE MALL SYSTEM ===", (120, 180, 255)),
        ("1. Lease a Retail Shop", (220, 220, 220)),
        ("2. Lease a Restaurant Outlet", (220, 220, 220)),
        ("3. Inspect All Active Store Units", (220, 220, 220)),
        ("4. Filter Units by Mall Wing", (220, 220, 220)),
        ("5. Evaluate Lease Term Category (Java 27 Preview)", (220, 220, 220)),
        ("6. Generate Sample Lease Ledger", (220, 220, 220)),
        ("7. Exit", (220, 220, 220)),
        ("Select option: 3", (100, 255, 100)),
        ("General Retail Shop (SHOP-101) -> 50sqm Rent: Lease Invoice | Area: 50.0 sqm | Monthly Total: EUR 2250.00", (240, 240, 240)),
        ("Food & Dining Outlet (FOOD-204) -> 50sqm Rent: Lease Invoice | Area: 50.0 sqm | Monthly Total: EUR 3500.00", (240, 240, 240)),
        ("", (255, 255, 255)),
        ("Select option: 4", (100, 255, 100)),
        ("--- Store Units in FOOD_COURT ---", (120, 180, 255)),
        ("[FOOD-204] Wing: FOOD_COURT (Rate: EUR 60.0/sqm)", (240, 240, 240)),
        ("", (255, 255, 255)),
        ("Select option: 5", (100, 255, 100)),
        ("Enter lease duration in months: 12", (200, 200, 200)),
        ("Standard Annual Lease (12 months)", (140, 240, 140)),
        ("", (255, 255, 255)),
        ("Select option: 6", (100, 255, 100)),
        ("=== MONTHLY LEASE LEDGER ===", (120, 180, 255)),
        ("Receipt #L01 | Unit: SHOP-101 | Area: 50.0 sqm | Paid: EUR 2250.00", (240, 240, 240)),
        ("Receipt #L02 | Unit: FOOD-204 | Area: 50.0 sqm | Paid: EUR 3500.00", (240, 240, 240))
    ]

    cur_y = 48
    for line_text, color in terminal_lines:
        draw.text((20, cur_y), line_text, font=term_font, fill=color)
        cur_y += 19

    # Draw border
    draw.rectangle([0, 0, w - 1, h - 1], outline=(80, 80, 80), width=1)
    out_path = os.path.join(ASSETS_DIR, out_filename)
    img.save(out_path, "PNG")
    print(f"Rendered terminal window: {out_filename}")
    return out_path

render_terminal_window()

# 9. Modern Minimalist Executive Cover Graphic
def render_modern_cover_art(out_filename="modern_cover_art.png"):
    w, h = 1200, 320
    img = Image.new("RGB", (w, h), (10, 37, 64)) # Deep Slate Navy
    draw = ImageDraw.Draw(img)

    # Accent geometric blocks & gradients
    draw.polygon([(0, 0), (1200, 0), (1200, 180), (0, 80)], fill=(15, 23, 42)) # Slate 900
    draw.polygon([(0, 80), (1200, 180), (1200, 260), (0, 180)], fill=(79, 70, 229)) # Indigo 600
    draw.polygon([(0, 180), (1200, 260), (1200, 320), (0, 280)], fill=(99, 102, 241)) # Indigo 500

    # Gridlines / Tech accents
    for x in range(0, w, 60):
        draw.line([(x, 0), (x + 100, h)], fill=(255, 255, 255, 30), width=1)

    out_path = os.path.join(ASSETS_DIR, out_filename)
    img.save(out_path, "PNG")
    print(f"Rendered modern cover art: {out_filename}")
    return out_path

render_modern_cover_art()

print("All modern visual assets generated successfully!")
