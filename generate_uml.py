import os
from PIL import Image, ImageDraw, ImageFont

ASSETS_DIR = "/Users/jayanth2498/MallManagementProject/report_assets"
out_path = os.path.join(ASSETS_DIR, "uml_diagram.png")

FONT_PATH = "/System/Library/Fonts/Menlo.ttc"
title_font = ImageFont.truetype(FONT_PATH, 16)
bold_font = ImageFont.truetype(FONT_PATH, 12)
font = ImageFont.truetype(FONT_PATH, 11)
small_font = ImageFont.truetype(FONT_PATH, 10)

WIDTH, HEIGHT = 1100, 780
img = Image.new("RGB", (WIDTH, HEIGHT), (255, 255, 255))
draw = ImageDraw.Draw(img)

# Outer box (package com.mall.management)
draw.rectangle([20, 20, WIDTH - 20, HEIGHT - 20], outline=(100, 100, 100), width=2)
draw.rectangle([20, 20, 180, 45], fill=(235, 240, 250), outline=(100, 100, 100), width=1)
draw.text((28, 26), "com.mall.management", font=bold_font, fill=(40, 60, 100))

# Title
title_text = "Mall Management System - UML Class Diagram"
draw.text(((WIDTH - draw.textlength(title_text, font=title_font)) // 2, 28), title_text, font=title_font, fill=(20, 40, 80))

def draw_uml_box(x, y, w, h, stereotype, name, fields, methods, header_bg=(240, 245, 255)):
    # Header
    draw.rectangle([x, y, x + w, y + h], outline=(60, 60, 60), fill=(255, 255, 255), width=2)
    header_h = 36 if stereotype else 24
    draw.rectangle([x, y, x + w, y + header_h], fill=header_bg, outline=(60, 60, 60), width=1)
    
    # Texts
    cur_y = y + 4
    if stereotype:
        st_text = f"«{stereotype}»"
        draw.text((x + (w - draw.textlength(st_text, font=small_font))//2, cur_y), st_text, font=small_font, fill=(80, 80, 80))
        cur_y += 14
        
    draw.text((x + (w - draw.textlength(name, font=bold_font))//2, cur_y), name, font=bold_font, fill=(0, 0, 0))
    
    # Fields line & fields
    cur_y = y + header_h
    draw.line([x, cur_y, x + w, cur_y], fill=(60, 60, 60), width=1)
    cur_y += 6
    for f_text in fields:
        draw.text((x + 8, cur_y), f_text, font=font, fill=(30, 30, 30))
        cur_y += 16
        
    # Methods line & methods
    draw.line([x, cur_y + 2, x + w, cur_y + 2], fill=(60, 60, 60), width=1)
    cur_y += 8
    for m_text in methods:
        draw.text((x + 8, cur_y), m_text, font=font, fill=(30, 30, 30))
        cur_y += 16

# 1. Main System (Top Middle)
draw_uml_box(
    x=40, y=70, w=350, h=300,
    stereotype="", name="MallManagementSystem",
    fields=[
        "- activeUnits: List<StoreUnit>",
        "- maxUnits: int"
    ],
    methods=[
        "+ MallManagementSystem(maxUnits: int)",
        "+ registerUnits(StoreUnit... units): void",
        "+ printUnitsByWing(targetWing: MallWing): void",
        "+ inspectUnitCategory(unit: StoreUnit): String",
        "+ categorizeLeaseMonths(months: int): String",
        "+ generateMonthlyLedger(LeaseReceipt[]): String",
        "+ main(args: String[]): void"
    ],
    header_bg=(230, 242, 255)
)

# 2. Exceptions (Top Right)
draw_uml_box(
    x=420, y=70, w=310, h=85,
    stereotype="Exception (Checked)", name="MallCapacityExceededException",
    fields=[],
    methods=[
        "+ MallCapacityExceededException(message: String)"
    ],
    header_bg=(255, 240, 240)
)

draw_uml_box(
    x=750, y=70, w=310, h=85,
    stereotype="RuntimeException (Unchecked)", name="InvalidLeaseTermException",
    fields=[],
    methods=[
        "+ InvalidLeaseTermException(message: String)"
    ],
    header_bg=(255, 240, 240)
)

# 3. TenantProfile (Below Exceptions)
draw_uml_box(
    x=750, y=175, w=310, h=145,
    stereotype="final (Custom Immutable)", name="TenantProfile",
    fields=[
        "- tenantName: String",
        "- contractSignedDate: Date"
    ],
    methods=[
        "+ TenantProfile(name: String, signed: Date)",
        "+ getTenantName(): String",
        "+ getContractSignedDate(): Date  // defensive copy"
    ],
    header_bg=(245, 255, 245)
)

# 4. LeaseReceipt (Record)
draw_uml_box(
    x=750, y=340, w=310, h=135,
    stereotype="record", name="LeaseReceipt",
    fields=[
        "+ receiptId: String",
        "+ unitCode: String",
        "+ areaSqMeters: double",
        "+ totalPaid: double"
    ],
    methods=[
        "+ record constructor, getters, equals, toString"
    ],
    header_bg=(255, 250, 235)
)

# 5. Interface Leasable (Middle Left)
draw_uml_box(
    x=420, y=175, w=310, h=155,
    stereotype="interface", name="Leasable",
    fields=[],
    methods=[
        "+ calculateMonthlyRent(area: double): double",
        "+ getFormattedLeaseInvoice(area: double): String",
        "- formatCurrency(amount: double): String",
        "+ static printComplianceNotice(): void"
    ],
    header_bg=(240, 235, 255)
)

# 6. MallWing Enum (Bottom Right)
draw_uml_box(
    x=750, y=495, w=310, h=175,
    stereotype="enum", name="MallWing",
    fields=[
        "NORTH_ATRIUM(45.0)",
        "FOOD_COURT(60.0)",
        "LUXURY_GALLERIA(120.0)",
        "- baseSqMeterRate: double"
    ],
    methods=[
        "+ MallWing(baseSqMeterRate: double)",
        "+ getBaseSqMeterRate(): double"
    ],
    header_bg=(255, 245, 235)
)

# 7. StoreUnit (Sealed Abstract Class - Center)
draw_uml_box(
    x=40, y=400, w=360, h=230,
    stereotype="sealed abstract", name="StoreUnit",
    fields=[
        "- unitCode: String",
        "- wing: MallWing",
        "- leaseStartDate: LocalDateTime"
    ],
    methods=[
        "+ StoreUnit(unitCode: String)",
        "+ StoreUnit(unitCode: String, wing: MallWing)",
        "+ getUnitCode(): String",
        "+ getWing(): MallWing",
        "+ getLeaseStartDate(): LocalDateTime",
        "+ calculateMonthlyRent(area: double): double",
        "+ calculateMonthlyRent(area: double, disc: double): double",
        "+ getUnitSummary(): String"
    ],
    header_bg=(240, 240, 250)
)

# 8. RetailShop (Bottom Left Subclass)
draw_uml_box(
    x=40, y=655, w=310, h=95,
    stereotype="final class", name="RetailShop",
    fields=[],
    methods=[
        "+ RetailShop(unitCode: String, wing: MallWing)"
    ],
    header_bg=(245, 245, 255)
)

# 9. RestaurantOutlet (Bottom Middle Subclass)
draw_uml_box(
    x=380, y=645, w=340, h=110,
    stereotype="final class", name="RestaurantOutlet",
    fields=[
        "- hasCommercialKitchen: boolean"
    ],
    methods=[
        "+ RestaurantOutlet(code, wing, kitchen)",
        "+ hasCommercialKitchen(): boolean",
        "+ calculateMonthlyRent(area: double): double"
    ],
    header_bg=(245, 245, 255)
)

# Connectors / Arrows
# Implementation line from StoreUnit to Leasable
draw.line([400, 450, 520, 450, 520, 332], fill=(80, 80, 180), width=2)
# Triangle arrowhead at Leasable
draw.polygon([(520, 332), (514, 342), (526, 342)], fill=(255, 255, 255), outline=(80, 80, 180))
draw.text((435, 432), "«implements»", font=small_font, fill=(80, 80, 180))

# Inheritance from RetailShop to StoreUnit
draw.line([190, 655, 190, 632], fill=(60, 60, 60), width=2)
draw.polygon([(190, 632), (184, 642), (196, 642)], fill=(255, 255, 255), outline=(60, 60, 60))
draw.text((120, 635), "«extends»", font=small_font, fill=(60, 60, 60))

# Inheritance from RestaurantOutlet to StoreUnit
draw.line([450, 645, 450, 610, 402, 610], fill=(60, 60, 60), width=2)
draw.polygon([(402, 610), (412, 604), (412, 616)], fill=(255, 255, 255), outline=(60, 60, 60))
draw.text((415, 595), "«extends»", font=small_font, fill=(60, 60, 60))

# Association: StoreUnit has MallWing
draw.line([402, 530, 748, 530], fill=(120, 80, 40), width=2)
draw.polygon([(748, 530), (738, 525), (738, 535)], fill=(120, 80, 40))
draw.text((560, 515), "uses / has MallWing", font=small_font, fill=(120, 80, 40))

# Composition/Aggregation: MallManagementSystem has StoreUnit
draw.line([210, 372, 210, 398], fill=(40, 80, 140), width=2)
draw.polygon([(210, 372), (204, 380), (210, 388), (216, 380)], fill=(40, 80, 140)) # Diamond
draw.text((220, 380), "1..* activeUnits", font=small_font, fill=(40, 80, 140))

img.save(out_path, "PNG")
print(f"UML diagram saved to {out_path}")
