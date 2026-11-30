import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

DOCX_PATH = "/Users/jayanth2498/MallManagementProject/Mall_Management_System_Report.docx"
ASSETS_DIR = "/Users/jayanth2498/MallManagementProject/report_assets"

doc = Document()

# Set page margins (1 inch all around)
for section in doc.sections:
    section.top_margin = Inches(1.0)
    section.bottom_margin = Inches(1.0)
    section.left_margin = Inches(1.0)
    section.right_margin = Inches(1.0)

# Colors
COLOR_PRIMARY = RGBColor(31, 78, 121)    # #1F4E79 Dark Navy
COLOR_SECONDARY = RGBColor(46, 117, 182) # #2E75B6 Steel Blue
COLOR_TEXT = RGBColor(38, 38, 38)        # #262626 Charcoal
COLOR_MUTED = RGBColor(89, 89, 89)       # #595959 Gray
COLOR_DARK = RGBColor(0, 0, 0)

def add_p(doc, text="", bold=False, italic=False, size_pt=11, color=COLOR_TEXT, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=6, space_before=0, line_spacing=1.15):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.line_spacing = line_spacing
    if text:
        r = p.add_run(text)
        r.font.name = "Calibri"
        r.font.size = Pt(size_pt)
        r.font.color.rgb = color
        r.font.bold = bold
        r.font.italic = italic
    return p

def add_h1(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(18)
    r.font.bold = True
    r.font.color.rgb = COLOR_PRIMARY
    return p

def add_h2(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(14)
    r.font.bold = True
    r.font.color.rgb = COLOR_SECONDARY
    return p

def add_h3(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(12)
    r.font.bold = True
    r.font.color.rgb = COLOR_PRIMARY
    return p

def add_bullet(doc, text, bold_prefix=""):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = "Calibri"
        r_pre.font.size = Pt(11)
        r_pre.font.bold = True
        r_pre.font.color.rgb = COLOR_TEXT
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(11)
    r.font.color.rgb = COLOR_TEXT
    return p

def add_num(doc, num_str, text, bold_prefix=""):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.25)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.line_spacing = 1.15
    r_num = p.add_run(f"{num_str} ")
    r_num.font.name = "Calibri"
    r_num.font.size = Pt(11)
    r_num.font.bold = True
    r_num.font.color.rgb = COLOR_PRIMARY
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = "Calibri"
        r_pre.font.size = Pt(11)
        r_pre.font.bold = True
        r_pre.font.color.rgb = COLOR_TEXT
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(11)
    r.font.color.rgb = COLOR_TEXT
    return p

def add_fig(doc, filename, caption_text, width_inches=5.8):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(8)
    p_img.paragraph_format.space_after = Pt(4)
    p_img.paragraph_format.keep_with_next = True
    img_path = os.path.join(ASSETS_DIR, filename)
    p_img.add_run().add_picture(img_path, width=Inches(width_inches))

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(2)
    p_cap.paragraph_format.space_after = Pt(12)
    r_cap = p_cap.add_run(caption_text)
    r_cap.font.name = "Calibri"
    r_cap.font.size = Pt(9.5)
    r_cap.font.italic = True
    r_cap.font.color.rgb = COLOR_MUTED
    return p_cap

def set_cell_background(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{hex_color}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

def add_user_story_card(table, story_id, title, persona_text, criteria_list, java_features_list):
    row_header = table.add_row()
    c0 = row_header.cells[0]
    c1 = row_header.cells[1]
    set_cell_background(c0, "1F4E79")
    set_cell_background(c1, "F2F4F7")
    set_cell_margins(c0, 120, 120, 150, 150)
    set_cell_margins(c1, 120, 120, 150, 150)
    
    p0 = c0.paragraphs[0]
    p0.paragraph_format.space_after = Pt(2)
    r0 = p0.add_run(story_id)
    r0.font.bold = True
    r0.font.color.rgb = RGBColor(255, 255, 255)
    
    p1 = c1.paragraphs[0]
    p1.paragraph_format.space_after = Pt(2)
    r1 = p1.add_run(title)
    r1.font.bold = True
    r1.font.color.rgb = COLOR_PRIMARY
    
    row_body = table.add_row()
    c_side = row_body.cells[0]
    c_main = row_body.cells[1]
    set_cell_margins(c_side, 100, 100, 150, 150)
    set_cell_margins(c_main, 100, 100, 150, 150)
    
    # Persona text
    p_persona = c_main.paragraphs[0]
    p_persona.paragraph_format.space_after = Pt(4)
    r_per = p_persona.add_run(persona_text)
    r_per.font.size = Pt(10)
    
    # Acceptance criteria
    p_crit_head = c_main.add_paragraph()
    p_crit_head.paragraph_format.space_before = Pt(4)
    p_crit_head.paragraph_format.space_after = Pt(2)
    r_ch = p_crit_head.add_run("Acceptance Criteria:")
    r_ch.font.bold = True
    r_ch.font.size = Pt(10)
    r_ch.font.color.rgb = COLOR_PRIMARY
    
    for crit in criteria_list:
        p_cr = c_main.add_paragraph(style='List Bullet')
        p_cr.paragraph_format.space_after = Pt(2)
        p_cr.paragraph_format.space_before = Pt(0)
        r_c = p_cr.add_run(crit)
        r_c.font.size = Pt(9.5)
        
    # Java Features
    p_feat_head = c_main.add_paragraph()
    p_feat_head.paragraph_format.space_before = Pt(4)
    p_feat_head.paragraph_format.space_after = Pt(2)
    r_fh = p_feat_head.add_run("Java Features:")
    r_fh.font.bold = True
    r_fh.font.size = Pt(10)
    r_fh.font.color.rgb = COLOR_SECONDARY
    
    for feat in java_features_list:
        p_f = c_main.add_paragraph(style='List Bullet')
        p_f.paragraph_format.space_after = Pt(2)
        p_f.paragraph_format.space_before = Pt(0)
        r_f = p_f.add_run(feat)
        r_f.font.size = Pt(9.5)

# ==========================================
# 1. COVER PAGE
# ==========================================
p_cov = doc.add_paragraph()
p_cov.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_cov.paragraph_format.space_before = Pt(0)
p_cov.paragraph_format.space_after = Pt(20)
p_cov.add_run().add_picture(os.path.join(ASSETS_DIR, "cover_banner.png"), width=Inches(6.5))

p_sp = doc.add_paragraph()
p_sp.paragraph_format.space_before = Pt(120)

p_title = doc.add_paragraph()
p_title.alignment = WD_ALIGN_PARAGRAPH.RIGHT
p_title.paragraph_format.space_after = Pt(4)
r_title = p_title.add_run("MALL MANAGEMENT\nSYSTEM (MMS)")
r_title.font.name = "Calibri"
r_title.font.size = Pt(32)
r_title.font.bold = True
r_title.font.color.rgb = COLOR_PRIMARY

p_sub = doc.add_paragraph()
p_sub.alignment = WD_ALIGN_PARAGRAPH.RIGHT
p_sub.paragraph_format.space_after = Pt(140)
r_sub = p_sub.add_run("CA Project - OOP Semester 1")
r_sub.font.name = "Calibri"
r_sub.font.size = Pt(16)
r_sub.font.color.rgb = COLOR_MUTED

p_abs_head = doc.add_paragraph()
p_abs_head.alignment = WD_ALIGN_PARAGRAPH.RIGHT
p_abs_head.paragraph_format.space_after = Pt(4)
r_ah = p_abs_head.add_run("Abstract")
r_ah.font.name = "Calibri"
r_ah.font.size = Pt(13)
r_ah.font.bold = True
r_ah.font.color.rgb = COLOR_SECONDARY

p_abs = doc.add_paragraph()
p_abs.alignment = WD_ALIGN_PARAGRAPH.RIGHT
p_abs.paragraph_format.space_after = Pt(0)
p_abs.paragraph_format.line_spacing = 1.2
r_ab = p_abs.add_run(
    "This project is a modular Mall Management System built using core object-oriented principles "
    "to manage retail units, restaurant outlets, and leasing operations efficiently. It demonstrates clean "
    "architecture through inheritance, interfaces, immutability, enums, exception handling, and functional-style filtering."
)
r_ab.font.name = "Calibri"
r_ab.font.size = Pt(10.5)
r_ab.font.color.rgb = COLOR_MUTED

doc.add_page_break()

# ==========================================
# 2. CONTENTS & LIST OF FIGURES
# ==========================================
add_h1(doc, "Contents")

toc_items = [
    ("1 Project Introduction", "4"),
    ("    1.1 Mall Management System (MMS)", "4"),
    ("    1.2 Project Overview", "4"),
    ("    1.3 Main Features", "4"),
    ("        1.3.1 Store Unit Management", "4"),
    ("        1.3.2 Wing and Outlet Classification", "4"),
    ("        1.3.3 Lease and Billing Management", "4"),
    ("        1.3.4 Unit Display and Filtering", "5"),
    ("        1.3.5 CLI-Based Interaction", "5"),
    ("    1.4 User Stories", "5"),
    ("        1.4.1 Functional User Stories (Java Feature-Oriented)", "5"),
    ("        1.4.2 Technical User Stories (Java Feature-Oriented)", "6"),
    ("2 Implementation", "8"),
    ("    2.1 Architecture", "8"),
    ("    2.2 UML Diagram", "9"),
    ("3 Java Features Implemented", "9"),
    ("    3.1 Java Fundamentals", "9"),
    ("        3.1.1 Classes", "9"),
    ("        3.1.2 this () vs this.", "10"),
    ("        3.1.3 Method Overloading", "10"),
    ("        3.1.4 Varargs", "11"),
    ("        3.1.5 LVTI (Local Variable Type Inference)", "11"),
    ("        3.1.6 Encapsulation", "12"),
    ("        3.1.7 Interfaces", "12"),
    ("        3.1.8 Inheritance", "13"),
    ("        3.1.9 Overriding and Polymorphism", "13"),
    ("        3.1.10 super() vs super.", "14"),
    ("        3.1.11 Exceptions (Checked and Unchecked)", "14"),
    ("        3.1.12 Enums", "16"),
    ("        3.1.13 Arrays", "17"),
    ("        3.1.14 Java Core API Usage", "17"),
    ("    3.2 Java Advanced Features", "18"),
    ("        3.2.1 Call-by-value and Defensive Copying", "18"),
    ("        3.2.2 Private, Default, and Static Interface Methods", "19"),
    ("        3.2.3 Records", "21"),
    ("        3.2.4 Custom Immutable Type", "21"),
    ("        3.2.5 Lambdas (Predicate)", "22"),
    ("        3.2.6 Switch Expressions and Pattern Matching", "23"),
    ("        3.2.7 Sealed Classes and Interfaces", "24"),
    ("    3.3 Java 25 Feature Implemented", "25"),
    ("        3.3.1 Flexible Constructor Body", "25"),
    ("4 Evaluation", "26"),
    ("    4.1 User Stories Completed", "26"),
    ("    4.2 Project Evaluation", "26"),
    ("5 Conclusion", "27"),
    ("    5.1 Key Learnings", "28"),
    ("        5.1.1 Strong Understanding of OOP Design", "28"),
    ("        5.1.2 Practical Use of Java Fundamentals", "28"),
    ("        5.1.3 Modern Java Features and Functional Programming", "28"),
    ("        5.1.4 Robust Error Handling Through Custom Exceptions", "28"),
    ("        5.1.5 Immutable and Defensive Programming Techniques", "28"),
    ("        5.1.6 Enhanced Architectural and CLI Design Skills", "28"),
    ("    5.2 Future Enhancements", "28"),
    ("        5.2.1 Data Persistence and Reporting", "28"),
    ("        5.2.2 Advanced User Interface and Access Control", "28"),
    ("        5.2.3 Version Tracking and Automation", "28"),
    ("    5.3 Summary", "29")
]

for title, page_str in toc_items:
    p_t = doc.add_paragraph()
    p_t.paragraph_format.space_after = Pt(2)
    p_t.paragraph_format.space_before = Pt(0)
    r_t = p_t.add_run(title)
    r_t.font.name = "Calibri"
    r_t.font.size = Pt(10)
    
    # Leader dots
    num_dots = max(70 - len(title), 5)
    r_dot = p_t.add_run(" " + "." * num_dots + " ")
    r_dot.font.color.rgb = COLOR_MUTED
    r_dot.font.size = Pt(9)
    
    r_pg = p_t.add_run(page_str)
    r_pg.font.bold = True
    r_pg.font.size = Pt(10)
    r_pg.font.color.rgb = COLOR_PRIMARY

doc.add_page_break()

# List of Figures
add_h1(doc, "List of Figures")

figures_list = [
    ("Figure 1: Class Implementation example-StoreUnit.", "10"),
    ("Figure 2: this () and this implementation in StoreUnit.java.", "10"),
    ("Figure 3: Method Overloading Implementation in StoreUnit.java.", "11"),
    ("Figure 4: Varargs implementation in MallManagementSystem.java.", "11"),
    ("Figure 5: LVTI Implementation in MallManagementSystem.java.", "11"),
    ("Figure 6: Encapsulation implementation in StoreUnit.java.", "12"),
    ("Figure 7: Interface Leasable with calculateMonthlyRent method.", "13"),
    ("Figure 8: RetailShop and RestaurantOutlet classes inherited from StoreUnit.", "13"),
    ("Figure 9: RestaurantOutlet class Overriding calculateMonthlyRent().", "13"),
    ("Figure 10: Polymorphism Implementation using Overloaded and Overridden Methods.", "14"),
    ("Figure 11: super() and super. Implementation in RestaurantOutlet.java.", "14"),
    ("Figure 12: MallCapacityExceededException Checked Exception Implementation.", "15"),
    ("Figure 13: Try Catch statement to manage MallCapacityExceededException.", "15"),
    ("Figure 14: InvalidLeaseTermException Unchecked Exception Implementation.", "15"),
    ("Figure 15: InvalidLeaseTermException is thrown in categorizeLeaseMonths.", "16"),
    ("Figure 16: MallWing Names and Rates as Enum.", "16"),
    ("Figure 17: MallWing constructor and getBaseSqMeterRate method.", "16"),
    ("Figure 18: Varargs which in the backend is treated as an array.", "17"),
    ("Figure 19: String APIs and Text Blocks implementation.", "17"),
    ("Figure 20: StringBuilder Implementation for Monthly Ledger.", "17"),
    ("Figure 21: ArrayList usage in MallManagementSystem.", "18"),
    ("Figure 22: Date and LocalDateTime API usage.", "18"),
    ("Figure 23: Call by Value Primitive Type.", "18"),
    ("Figure 24: Call by Value Object Reference.", "18"),
    ("Figure 25: Defensive Copying in TenantProfile.", "19"),
    ("Figure 26: Private Method in Leasable Interface to format currency.", "19"),
    ("Figure 27: Default Interface method getFormattedLeaseInvoice.", "20"),
    ("Figure 28: Static Interface Method printComplianceNotice.", "20"),
    ("Figure 29: Records Implementation in LeaseReceipt.java.", "21"),
    ("Figure 30: TenantProfile as Custom Immutable Class.", "21"),
    ("Figure 31: Lambda and Predicate used to filter units by MallWing.", "22"),
    ("Figure 32: Method Reference Implementation in stream pipeline.", "23"),
    ("Figure 33: Switch Expression and Pattern Matching for Unit Category.", "24"),
    ("Figure 34: Sealed Class Implementation in StoreUnit.java.", "25"),
    ("Figure 35: Flexible constructor body implementation in StoreUnit.java.", "25")
]

for fig_title, fig_pg in figures_list:
    p_f = doc.add_paragraph()
    p_f.paragraph_format.space_after = Pt(2)
    p_f.paragraph_format.space_before = Pt(0)
    r_ft = p_f.add_run(fig_title)
    r_ft.font.name = "Calibri"
    r_ft.font.size = Pt(9.5)
    
    num_dots = max(75 - len(fig_title), 5)
    r_dot = p_f.add_run(" " + "." * num_dots + " ")
    r_dot.font.color.rgb = COLOR_MUTED
    r_dot.font.size = Pt(9)
    
    r_fpg = p_f.add_run(fig_pg)
    r_fpg.font.bold = True
    r_fpg.font.size = Pt(9.5)
    r_fpg.font.color.rgb = COLOR_PRIMARY

doc.add_page_break()

# ==========================================
# 3. SECTION 1: PROJECT INTRODUCTION
# ==========================================
add_h1(doc, "1 Project Introduction")

add_h2(doc, "1.1 Mall Management System (MMS)")
add_p(doc, 
    "The Mall Management System (MMS) is a command-line-based Java application designed to efficiently "
    "manage commercial retail units, dining outlets, lease terms, and financial operations within a shopping centre "
    "such as Athlone Town Centre. Built using advanced Object-Oriented Programming (OOP) principles and modern "
    "Java language features, the system provides a robust, extensible, and maintainable platform for commercial "
    "leasing administrators, property managers, and retail operations teams."
)

add_h2(doc, "1.2 Project Overview")
add_p(doc,
    "MMS allows administrators to perform all essential commercial property management tasks through an intuitive "
    "and interactive CLI interface. The system leverages core OOP concepts including classes, interfaces, abstract "
    "classes, records, enums, and sealed hierarchies, alongside modern Java language enhancements such as pattern "
    "matching with switch expressions, lambda expressions, streams, method references, and defensive copying, "
    "ensuring both high runtime performance and state safety."
)
add_p(doc,
    "The application is architected to cleanly decouple business logic from the user presentation layer. Core domain "
    "entities such as StoreUnit, RetailShop, RestaurantOutlet, and TenantProfile maintain high cohesion, while "
    "central services like MallManagementSystem manage unit registration, capacity validation, lease billing calculations, "
    "and monthly financial ledger generation."
)

add_h2(doc, "1.3 Main Features")

add_h3(doc, "1.3.1 Store Unit Management")
add_bullet(doc, "Register retail shops and restaurant outlets into active commercial leasing rosters.")
add_bullet(doc, "Enforce strict physical mall capacity constraints with checked exception handling.")
add_bullet(doc, "Support batch registration of store units using Java variable-length argument lists (varargs).")

add_h3(doc, "1.3.2 Wing and Outlet Classification")
add_bullet(doc, "Classify store units across commercial mall wings (North Atrium, Food Court, Luxury Galleria).")
add_bullet(doc, "Differentiate general retail shops from commercial dining outlets with kitchen extraction facilities.")
add_bullet(doc, "Automate differential base rate calculations based on mall wing valuation and premium amenities.")

add_h3(doc, "1.3.3 Lease and Billing Management")
add_bullet(doc, "Calculate monthly rent based on floor area (square meters), wing rate, and kitchen maintenance surcharges.")
add_bullet(doc, "Generate standardized commercial lease invoices with VAT and safety levy compliance notices.")
add_bullet(doc, "Produce immutable monthly lease ledger snapshots using Java records and StringBuilder formatting.")

add_h3(doc, "1.3.4 Unit Display and Filtering")
add_bullet(doc, "List all active leased units with category inspection and formatted invoice calculations.")
add_bullet(doc, "Filter active units dynamically by mall wing using Java Functional Predicates and Stream pipelines.")
add_bullet(doc, "Evaluate lease term categories and multi-year loyalty rebates using pattern matching switch expressions.")

add_h3(doc, "1.3.5 CLI-Based Interaction")
add_bullet(doc, "Interactive command-line interface featuring modern Java text block multi-line menus.")
add_bullet(doc, "Comprehensive error handling with custom checked and unchecked exceptions for resilient operation.")

add_h2(doc, "1.4 User Stories")
add_p(doc, "The project requirements and engineering scope are structured around functional and technical user stories:")

add_h3(doc, "1.4.1 Functional User Stories (Java Feature-Oriented)")

table_f = doc.add_table(rows=0, cols=2)
table_f.alignment = WD_TABLE_ALIGNMENT.CENTER
table_f.autofit = False
table_f.columns[0].width = Inches(1.2)
table_f.columns[1].width = Inches(5.3)

add_user_story_card(
    table_f, "F-001", "Register Store Units",
    "As a mall administrator,\nI want to register store units using flexible constructors,\nSo that I can assign units with default or specific wing configurations.",
    [
        "StoreUnit supports multiple constructor overloads using this() constructor chaining.",
        "Constructor allows assignment with just unit code or unit code + specific MallWing.",
        "System records automatic lease start timestamps on object creation."
    ],
    ["this() constructor chaining", "Constructor overloading", "Local Variable Type Inference (LVTI)", "LocalDateTime API"]
)

add_user_story_card(
    table_f, "F-002", "Lease Restaurant Outlet",
    "As a mall administrator,\nI want to lease restaurant outlets with commercial kitchen specifications,\nSo that kitchen extraction fees are automatically factored into monthly rent.",
    [
        "RestaurantOutlet extends StoreUnit and adds boolean hasCommercialKitchen attribute.",
        "Overridden calculateMonthlyRent() applies EUR 500.00 surcharge for kitchen extraction.",
        "Superclass constructor and calculation methods are cleanly reused via super() and super."
    ],
    ["Inheritance", "super() constructor call", "super.method() delegation", "Method overriding"]
)

add_user_story_card(
    table_f, "F-003", "Calculate Rent & Invoicing",
    "As a mall leasing manager,\nI want standardized rent calculations and formatted commercial invoices,\nSo that billing conforms to mall authority compliance standards.",
    [
        "Leasable interface defines calculateMonthlyRent(double areaSqMeters) contract.",
        "Default interface method getFormattedLeaseInvoice() generates standardized billing text.",
        "Private interface helper formats currency amounts; static method issues compliance notices."
    ],
    ["Interfaces", "Default interface methods", "Private interface methods", "Static interface methods"]
)

add_user_story_card(
    table_f, "F-004", "Enforce Capacity Constraints",
    "As a property manager,\nI want the system to reject new leases when mall capacity is reached,\nSo that physical space is never over-committed.",
    [
        "MallManagementSystem enforces maximum unit limit configured during instantiation.",
        "Attempting to register units beyond capacity throws checked MallCapacityExceededException.",
        "CLI catches checked exception and displays descriptive warning to user."
    ],
    ["Checked Exceptions (Exception)", "try-catch exception handling", "Encapsulated capacity validation"]
)

add_user_story_card(
    table_f, "F-005", "Filter Units by Mall Wing",
    "As a commercial leasing agent,\nI want to filter units by mall wing using functional predicates,\nSo that I can inspect specific retail zones quickly.",
    [
        "System creates Predicate<StoreUnit> dynamically based on target MallWing.",
        "Stream pipeline filters active units and maps to formatted summaries.",
        "Method references used for high readability in stream output."
    ],
    ["Lambdas & Predicate<T>", "Java Stream API", "Method references (Class::method)", "Enums"]
)

add_user_story_card(
    table_f, "F-006", "Categorize Lease Terms",
    "As a contract administrator,\nI want to evaluate lease terms in months into commercial tiers,\nSo that pop-up, standard, and anchor multi-year leases are appropriately classified.",
    [
        "Switch expression evaluates duration in months with pattern matching and guards (when).",
        "Non-positive lease durations throw unchecked InvalidLeaseTermException.",
        "Anchor multi-year leases automatically qualify for 10% loyalty rebate."
    ],
    ["Switch expressions", "Pattern matching with guards", "Unchecked Exceptions (RuntimeException)"]
)

add_user_story_card(
    table_f, "F-007", "Generate Monthly Lease Ledger",
    "As a financial auditor,\nI want to generate a monthly lease ledger from immutable receipts,\nSo that audit snapshots cannot be modified after issuance.",
    [
        "LeaseReceipt modeled as immutable Java record.",
        "generateMonthlyLedger() processes receipt arrays using StringBuilder.",
        "Formatted ledger outputs receipts with formatted currency totals."
    ],
    ["Java Records", "StringBuilder", "Arrays", "String.format"]
)

add_h3(doc, "1.4.2 Technical User Stories (Java Feature-Oriented)")

table_t = doc.add_table(rows=0, cols=2)
table_t.alignment = WD_TABLE_ALIGNMENT.CENTER
table_t.autofit = False
table_t.columns[0].width = Inches(1.2)
table_t.columns[1].width = Inches(5.3)

add_user_story_card(
    table_t, "T-001", "Sealed Class Hierarchy",
    "As a software architect,\nI want to restrict the inheritance hierarchy of StoreUnit,\nSo that only verified RetailShop and RestaurantOutlet subclasses can be created.",
    [
        "StoreUnit declared as sealed abstract class with explicit permits clause.",
        "RetailShop and RestaurantOutlet declared as final subclasses.",
        "Ensures exhaustive compile-time pattern matching in switch expressions."
    ],
    ["Sealed classes (sealed, permits)", "Final classes", "Compile-time exhaustiveness"]
)

add_user_story_card(
    table_t, "T-002", "Custom Immutable Domain Type",
    "As a software engineer,\nI want TenantProfile to be strictly immutable with defensive copying,\nSo that contract signature timestamps cannot be corrupted externally.",
    [
        "TenantProfile declared as final class with private final fields.",
        "Constructor creates defensive copy of mutable java.util.Date parameter.",
        "Getter returns new Date instance to prevent external mutation."
    ],
    ["Custom immutable class", "Defensive copying (input/output)", "Information hiding"]
)

add_user_story_card(
    table_t, "T-003", "Interface Evolution Features",
    "As a developer,\nI want to use modern interface constructs in Leasable,\nSo that common billing algorithms are shared while preserving encapsulation.",
    [
        "calculateMonthlyRent() abstract contract.",
        "default getFormattedLeaseInvoice() provides concrete implementation.",
        "private formatCurrency() encapsulates currency formatting logic.",
        "static printComplianceNotice() serves as utility method on interface."
    ],
    ["Default interface methods", "Private interface methods", "Static interface methods"]
)

add_user_story_card(
    table_t, "T-004", "Varargs Batch Processing",
    "As an API designer,\nI want registerUnits() to accept variable numbers of store units,\nSo that single or batch registration calls are clean and syntactic.",
    [
        "Method signature declared as registerUnits(StoreUnit... units).",
        "Compiler converts varargs parameter to StoreUnit[] array internally.",
        "Enhanced for-loop iterates through units with capacity checks."
    ],
    ["Varargs (Type...)", "Array handling", "Capacity validation"]
)

add_user_story_card(
    table_t, "T-005", "Pattern Matching with Switch",
    "As a developer,\nI want to use switch pattern matching to inspect store unit subclasses,\nSo that type casting boilerplate is completely eliminated.",
    [
        "inspectUnitCategory() switches directly on StoreUnit reference.",
        "Type patterns automatically cast to RestaurantOutlet r and RetailShop s.",
        "Exhaustive coverage guaranteed by sealed hierarchy."
    ],
    ["Switch expressions", "Pattern matching for instanceof/switch", "Sealed type integration"]
)

add_user_story_card(
    table_t, "T-006", "Robust Exception Hierarchy",
    "As a system designer,\nI want checked and unchecked exceptions for distinct failure modes,\nSo that recoverable capacity limits require handling while invalid terms abort.",
    [
        "MallCapacityExceededException extends Exception (Checked).",
        "InvalidLeaseTermException extends RuntimeException (Unchecked).",
        "Explicit checked exception propagation and CLI try-catch recovery."
    ],
    ["Checked exceptions", "Unchecked exceptions", "Exception propagation"]
)

add_user_story_card(
    table_t, "T-007", "Functional Stream Pipeline",
    "As a backend engineer,\nI want to filter units using functional predicates and method references,\nSo that query logic is expressive and declarative.",
    [
        "Predicate<StoreUnit> encapsulates wing matching filter.",
        "Stream pipeline uses .filter(), .map(), and .forEach().",
        "StoreUnit::getUnitSummary and System.out::println passed as method references."
    ],
    ["java.util.function.Predicate", "Stream API", "Method references"]
)

add_user_story_card(
    table_t, "T-008", "Flexible Constructor Bodies",
    "As a modern Java developer,\nI want to leverage Java 25 flexible constructor bodies,\nSo that arguments can be validated and normalized before invoking this() or super().",
    [
        "StoreUnit constructor demonstrates pre-construction statements prior to this().",
        "Normalizes unit codes and verifies preconditions before constructor delegation.",
        "Conforms to modern Java preview features (JEP 482 / JEP 492)."
    ],
    ["Flexible constructor bodies (Java 25 preview)", "Pre-construction validation", "Definite assignment"]
)

doc.add_page_break()

# ==========================================
# 4. SECTION 2: IMPLEMENTATION & ARCHITECTURE
# ==========================================
add_h1(doc, "2 Implementation")

add_h2(doc, "2.1 Architecture")
add_p(doc,
    "The architecture of the Mall Management System is designed following clean, layered object-oriented design "
    "principles. At its foundation, the system separates domain entities, contract interfaces, value objects, "
    "exceptions, and orchestration logic into distinct, highly cohesive components:"
)
add_p(doc,
    "At the domain core, StoreUnit acts as a sealed abstract base class implementing the Leasable interface. It encapsulates "
    "essential commercial attributes including unitCode, wing (an instance of the MallWing enum), and leaseStartDate "
    "(a LocalDateTime instance). Inheritance is strictly bounded through the sealed modifier with an explicit permits "
    "clause allowing only two concrete subclasses: RetailShop (representing standard retail stores) and RestaurantOutlet "
    "(representing food & beverage establishments with specialized kitchen extraction equipment). RestaurantOutlet overrides "
    "calculateMonthlyRent() to incorporate a dedicated commercial kitchen surcharge while delegating base rent calculations "
    "to the superclass via super.calculateMonthlyRent()."
)
add_p(doc,
    "The Leasable interface provides behavioral abstraction for commercial billing. In addition to the abstract calculateMonthlyRent "
    "method, it demonstrates modern interface evolution by supplying a default method getFormattedLeaseInvoice(), a private helper "
    "method formatCurrency() for string formatting, and a static method printComplianceNotice() that outputs statutory VAT "
    "and safety compliance regulations."
)
add_p(doc,
    "Immutability and state protection are reinforced through specialized types. TenantProfile is authored as a custom "
    "immutable class that employs defensive copying on both constructor entry and getter exit to protect its java.util.Date "
    "timestamp from external modification. LeaseReceipt is implemented as a lightweight, boilerplate-free Java record to "
    "represent immutable financial audit entries."
)
add_p(doc,
    "System orchestration and user interaction are handled by MallManagementSystem. It maintains an ArrayList of active "
    "StoreUnit references up to an administratively configured capacity limit (maxUnits). Unit registration accepts "
    "variable arguments (varargs) and enforces capacity limits by throwing the checked MallCapacityExceededException. "
    "Unit inspection and lease term evaluation utilize Java switch expressions with pattern matching, while wing-based filtering "
    "is realized using functional Predicate<StoreUnit> instances and Java Stream pipelines with method references."
)

add_h2(doc, "2.2 UML Diagram")
add_p(doc,
    "The complete static class structure, relationships, interfaces, enums, records, and exceptions are illustrated "
    "in the UML Class Diagram below:"
)

add_fig(doc, "uml_diagram.png", "Mall Management System - Complete UML Class Diagram", width_inches=6.2)

doc.add_page_break()

# ==========================================
# 5. SECTION 3: JAVA FEATURES IMPLEMENTED
# ==========================================
add_h1(doc, "3 Java Features Implemented")

add_h2(doc, "3.1 Java Fundamentals")

add_h3(doc, "3.1.1 Classes")
add_num(doc, "1.", "In Java, classes serve as the blueprint and template from which individual objects are instantiated.")
add_num(doc, "2.", "In MMS, StoreUnit, RetailShop, RestaurantOutlet, TenantProfile, and MallManagementSystem are all classes.")
add_num(doc, "3.", "StoreUnit is declared abstract and sealed, establishing a secure foundational contract for specialized shop units.")
add_num(doc, "4.", "RetailShop and RestaurantOutlet are concrete subclasses encapsulating distinct commercial attributes and billing behaviors.")

add_fig(doc, "fig1_class.png", "Figure 1: Class Implementation example-StoreUnit.")

add_h3(doc, "3.1.2 this () vs this.")
add_num(doc, "1.", "this() is used for constructor chaining, allowing one constructor to invoke another constructor within the same class.")
add_num(doc, "2.", "this. is a reference keyword that resolves ambiguity between instance member fields and local parameter variables.")
add_num(doc, "3.", "In StoreUnit.java, the single-argument constructor delegates to the two-argument constructor via this(unitCode, MallWing.NORTH_ATRIUM), while field assignments use this.unitCode and this.wing.")

add_fig(doc, "fig2_this.png", "Figure 2: this () and this implementation in StoreUnit.java.")

add_h3(doc, "3.1.3 Method Overloading")
add_num(doc, "1.", "Method overloading allows multiple methods within the same class to share the same name, differentiated by parameter lists.")
add_num(doc, "2.", "In StoreUnit, calculateMonthlyRent(double areaSqMeters) calculates base rent from floor area and wing rate.")
add_num(doc, "3.", "An overloaded variant, calculateMonthlyRent(double areaSqMeters, double promotionalDiscountPercent), computes discounted rent for promotional tenant agreements.")

add_fig(doc, "fig3_method_overloading.png", "Figure 3: Method Overloading Implementation in StoreUnit.java.")

add_h3(doc, "3.1.4 Varargs")
add_num(doc, "1.", "Variable-length argument lists (varargs) enable a method to accept zero, one, or multiple arguments of a specified type.")
add_num(doc, "2.", "In MallManagementSystem, registerUnits(StoreUnit... units) allows leasing administrators to register multiple units in a single invocation.")
add_num(doc, "3.", "Behind the scenes, the Java compiler wraps the passed parameters into a StoreUnit[] array.")

add_fig(doc, "fig4_varargs.png", "Figure 4: Varargs implementation in MallManagementSystem.java.")

add_h3(doc, "3.1.5 LVTI (Local Variable Type Inference)")
add_num(doc, "1.", "Local Variable Type Inference (var), introduced in Java 10, lets the compiler infer variable types from initializers.")
add_num(doc, "2.", "LVTI reduces boilerplate verbosity while maintaining strict compile-time static type safety.")
add_num(doc, "3.", "In MallManagementSystem, var is used in loops (var u : units) and object instantiations (var mall = new MallManagementSystem(5); var sb = new StringBuilder(...)).")

add_fig(doc, "fig5_lvti.png", "Figure 5: LVTI Implementation in MallManagementSystem.java.")

add_h3(doc, "3.1.6 Encapsulation")
add_num(doc, "1.", "Encapsulation restricts direct external access to internal object state and exposes controlled access via public methods.")
add_num(doc, "2.", "All instance fields in StoreUnit, RestaurantOutlet, and TenantProfile are declared private and final.")
add_num(doc, "3.", "Public getter methods (getUnitCode(), getWing(), getLeaseStartDate()) provide read-only access, maintaining object integrity.")

add_fig(doc, "fig6_encapsulation.png", "Figure 6: Encapsulation implementation in StoreUnit.java.")

add_h3(doc, "3.1.7 Interfaces")
add_num(doc, "1.", "An interface defines a behavioral contract that implementing classes must fulfill.")
add_num(doc, "2.", "The Leasable interface declares calculateMonthlyRent(double areaSqMeters), ensuring all leasable units implement rental pricing.")
add_num(doc, "3.", "StoreUnit implements Leasable, binding all subclasses (RetailShop and RestaurantOutlet) to the leasing contract.")

add_fig(doc, "fig7_interface.png", "Figure 7: Interface Leasable with calculateMonthlyRent method.")

add_h3(doc, "3.1.8 Inheritance")
add_num(doc, "1.", "Inheritance establishes an 'is-a' relationship, enabling child classes to inherit attributes and methods from a superclass.")
add_num(doc, "2.", "RetailShop and RestaurantOutlet inherit unitCode, wing, and leaseStartDate from the abstract superclass StoreUnit.")
add_num(doc, "3.", "This promotes code reuse, modularity, and unified polymorphic treatment across the leasing system.")

add_fig(doc, "fig8_inheritance.png", "Figure 8: RetailShop and RestaurantOutlet classes inherited from StoreUnit.")

add_h3(doc, "3.1.9 Overriding and Polymorphism")
add_num(doc, "1.", "Method overriding allows a subclass to provide a specialized implementation of a method defined in its superclass.")
add_num(doc, "2.", "RestaurantOutlet overrides calculateMonthlyRent() to add a EUR 500.00 commercial kitchen extraction surcharge.")
add_num(doc, "3.", "Polymorphism enables the system to treat all units uniformly as StoreUnit or Leasable; at runtime, Java's dynamic method dispatch automatically executes the correct specialized method.")

add_fig(doc, "fig9_overriding.png", "Figure 9: RestaurantOutlet class Overriding calculateMonthlyRent().")
add_fig(doc, "fig10_polymorphism.png", "Figure 10: Polymorphism Implementation using Overloaded and Overridden Methods.")

add_h3(doc, "3.1.10 super() vs super.")
add_num(doc, "1.", "super() explicitly invokes the immediate superclass constructor to initialize inherited fields.")
add_num(doc, "2.", "super. provides a reference to superclass methods, allowing subclasses to extend rather than completely replace behavior.")
add_num(doc, "3.", "In RestaurantOutlet, super(unitCode, wing) initializes StoreUnit fields, while super.calculateMonthlyRent(areaSqMeters) obtains the baseline wing rent.")

add_fig(doc, "fig11_super.png", "Figure 11: super() and super. Implementation in RestaurantOutlet.java.")

add_h3(doc, "3.1.11 Exceptions (Checked and Unchecked)")
add_num(doc, "1.", "Checked exceptions inherit from java.lang.Exception and represent recoverable conditions that must be caught or declared throws.")
add_num(doc, "2.", "MallCapacityExceededException is a custom checked exception thrown when registering units beyond the mall's capacity.")
add_num(doc, "3.", "The CLI encapsulates unit registration within a try-catch block, recovering gracefully and reporting the error to the user.")
add_num(doc, "4.", "Unchecked exceptions inherit from java.lang.RuntimeException and represent programming or input validity errors that do not require mandatory handling.")
add_num(doc, "5.", "InvalidLeaseTermException is a custom unchecked exception thrown when lease months are non-positive.")

add_fig(doc, "fig12_checked_exception.png", "Figure 12: MallCapacityExceededException Checked Exception Implementation.")
add_fig(doc, "fig13_try_catch.png", "Figure 13: Try Catch statement to manage MallCapacityExceededException.")
add_fig(doc, "fig14_unchecked_exception.png", "Figure 14: InvalidLeaseTermException Unchecked Exception Implementation.")
add_fig(doc, "fig15_exception_thrown.png", "Figure 15: InvalidLeaseTermException is thrown in categorizeLeaseMonths.")

add_h3(doc, "3.1.12 Enums")
add_num(doc, "1.", "Enums define a type-safe collection of fixed constants with optional fields, constructors, and methods.")
add_num(doc, "2.", "MallWing defines the mall's commercial wings: NORTH_ATRIUM (EUR 45.0/sqm), FOOD_COURT (EUR 60.0/sqm), and LUXURY_GALLERIA (EUR 120.0/sqm).")
add_num(doc, "3.", "Each enum constant encapsulates its baseSqMeterRate, accessible via getBaseSqMeterRate().")

add_fig(doc, "fig16_enum_constants.png", "Figure 16: MallWing Names and Rates as Enum.")
add_fig(doc, "fig17_enum_methods.png", "Figure 17: MallWing constructor and getBaseSqMeterRate method.")

add_h3(doc, "3.1.13 Arrays")
add_num(doc, "1.", "Arrays are fixed-size, contiguous memory data structures holding elements of a uniform type.")
add_num(doc, "2.", "In MMS, arrays are used directly in generateMonthlyLedger(LeaseReceipt[] receipts) to iterate over billing records.")
add_num(doc, "3.", "Additionally, the varargs parameter StoreUnit... units in registerUnits is internally backed by an array.")

add_fig(doc, "fig18_varargs_array.png", "Figure 18: Varargs which in the backend is treated as an array.")

add_h3(doc, "3.1.14 Java Core API Usage")
add_num(doc, "1.", "String & Text Blocks: String.format(\"EUR %.2f\", amount) formats monetary amounts, while Java 15+ Text Blocks (\"\"\") format multi-line CLI menus.")
add_num(doc, "2.", "StringBuilder: Used in generateMonthlyLedger to construct multi-line financial reports efficiently without excessive object allocations.")
add_num(doc, "3.", "List & ArrayList: activeUnits is maintained as an ArrayList<StoreUnit>, offering dynamic resizing and fast indexed access.")
add_num(doc, "4.", "Date & LocalDateTime APIs: java.util.Date is used in TenantProfile to demonstrate legacy defensive copying, while java.time.LocalDateTime is used in StoreUnit for modern, immutable timestamp tracking.")

add_fig(doc, "fig19_string_apis.png", "Figure 19: String APIs and Text Blocks implementation.")
add_fig(doc, "fig20_stringbuilder.png", "Figure 20: StringBuilder Implementation for Monthly Ledger.")
add_fig(doc, "fig21_arraylist.png", "Figure 21: ArrayList usage in MallManagementSystem.")
add_fig(doc, "fig22_date_api.png", "Figure 22: Date and LocalDateTime API usage.")

add_h2(doc, "3.2 Java Advanced Features")

add_h3(doc, "3.2.1 Call-by-value and Defensive Copying")
add_num(doc, "1.", "Java strictly employs call-by-value evaluation: primitive arguments copy literal bits, while object arguments copy object reference values.")
add_num(doc, "2.", "When primitives like areaSqMeters or promotionalDiscountPercent are passed to calculateMonthlyRent, changes inside the method cannot affect caller variables.")
add_num(doc, "3.", "Defensive copying creates independent copies of mutable objects when accepting them in constructors or returning them from getters.")
add_num(doc, "4.", "In TenantProfile, contractSignedDate is cloned via new Date(contractSignedDate.getTime()) in both constructor and getter, completely isolating internal state from external tampering.")

add_fig(doc, "fig23_call_by_value_primitive.png", "Figure 23: Call by Value Primitive Type.")
add_fig(doc, "fig24_call_by_value_object.png", "Figure 24: Call by Value Object Reference.")
add_fig(doc, "fig25_defensive_copying.png", "Figure 25: Defensive Copying in TenantProfile.")

add_h3(doc, "3.2.2 Private, Default, and Static Interface Methods")
add_num(doc, "1.", "Private interface methods: formatCurrency() acts as an encapsulated helper within Leasable, sharing formatting logic across interface methods without polluting public APIs.")
add_num(doc, "2.", "Default interface methods: getFormattedLeaseInvoice() provides standard invoicing logic inherited by all implementing classes.")
add_num(doc, "3.", "Static interface methods: printComplianceNotice() provides a standalone utility method called directly via Leasable.printComplianceNotice().")

add_fig(doc, "fig26_private_interface_method.png", "Figure 26: Private Method in Leasable Interface to format currency.")
add_fig(doc, "fig27_default_interface_method.png", "Figure 27: Default Interface method getFormattedLeaseInvoice.")
add_fig(doc, "fig28_static_interface_method.png", "Figure 28: Static Interface Method printComplianceNotice.")

add_h3(doc, "3.2.3 Records")
add_num(doc, "1.", "Records, introduced in Java 16, provide a compact syntax for declaring immutable data-carrier classes.")
add_num(doc, "2.", "The compiler automatically generates canonical constructor, private final fields, accessors, equals(), hashCode(), and toString().")
add_num(doc, "3.", "LeaseReceipt is declared in a single line: public record LeaseReceipt(String receiptId, String unitCode, double areaSqMeters, double totalPaid) {}.")

add_fig(doc, "fig29_records.png", "Figure 29: Records Implementation in LeaseReceipt.java.")

add_h3(doc, "3.2.4 Custom Immutable Type")
add_num(doc, "1.", "A custom immutable class prevents its observable state from changing after instantiation, ensuring thread-safety and predictability.")
add_num(doc, "2.", "TenantProfile is declared final to prevent subclassing, with private final fields and no mutator setters.")
add_num(doc, "3.", "Defensive copying on the mutable Date field guarantees deep immutability.")

add_fig(doc, "fig30_custom_immutable.png", "Figure 30: TenantProfile as Custom Immutable Class.")

add_h3(doc, "3.2.5 Lambdas (Predicate)")
add_num(doc, "1.", "Lambda expressions provide concise inline implementations of functional interfaces.")
add_num(doc, "2.", "Predicate<StoreUnit> represents a boolean condition: wingFilter = u -> u.getWing() == targetWing.")
add_num(doc, "3.", "Method references (StoreUnit::getUnitSummary and System.out::println) streamline stream pipelines for printing filtered units.")

add_fig(doc, "fig31_lambda_predicate.png", "Figure 31: Lambda and Predicate used to filter units by MallWing.")
add_fig(doc, "fig32_method_reference.png", "Figure 32: Method Reference Implementation in stream pipeline.")

add_h3(doc, "3.2.6 Switch Expressions and Pattern Matching")
add_num(doc, "1.", "Switch expressions return values directly, utilize arrow syntax (->), and eliminate fall-through errors.")
add_num(doc, "2.", "Type pattern matching in inspectUnitCategory() matches on StoreUnit subclasses (case RestaurantOutlet r, case RetailShop s) without manual casting.")
add_num(doc, "3.", "Primitive pattern matching in categorizeLeaseMonths() applies pattern guards (case int m when m <= 0, case int m when m <= 12) for concise business logic.")

add_fig(doc, "fig33_switch_expression.png", "Figure 33: Switch Expression and Pattern Matching for Unit Category.")

add_h3(doc, "3.2.7 Sealed Classes and Interfaces")
add_num(doc, "1.", "Sealed classes restrict inheritance to an explicitly specified set of subclasses using the sealed and permits keywords.")
add_num(doc, "2.", "StoreUnit permits only RetailShop and RestaurantOutlet, preventing unauthorized subclasses.")
add_num(doc, "3.", "This guarantees exhaustive compile-time pattern matching in switch expressions without requiring a default clause.")

add_fig(doc, "fig34_sealed_class.png", "Figure 34: Sealed Class Implementation in StoreUnit.java.")

add_h2(doc, "3.3 Java 25 Feature Implemented")

add_h3(doc, "3.3.1 Flexible Constructor Body")
add_num(doc, "1.", "Flexible Constructor Bodies (introduced under preview in Java 22+ as JEP 482 / JEP 492) relax the historic constraint requiring this() or super() to be the very first statement in a constructor.")
add_num(doc, "2.", "Statements are now permitted before constructor delegation to validate arguments, normalize data, or compute temporary variables before invoking another constructor.")
add_num(doc, "3.", "In StoreUnit, input unit codes are validated and normalized prior to chaining to this(normalizedCode, MallWing.NORTH_ATRIUM), improving code readability and robustness.")

add_fig(doc, "fig35_flexible_constructor.png", "Figure 35: Flexible constructor body implementation in StoreUnit.java.")

doc.add_page_break()

# ==========================================
# 6. SECTION 4: EVALUATION
# ==========================================
add_h1(doc, "4 Evaluation")

add_h2(doc, "4.1 User Stories Completed")

table_eval = doc.add_table(rows=1, cols=3)
table_eval.alignment = WD_TABLE_ALIGNMENT.CENTER
table_eval.autofit = False
table_eval.columns[0].width = Inches(1.3)
table_eval.columns[1].width = Inches(4.0)
table_eval.columns[2].width = Inches(1.2)

# Table header
hdr_cells = table_eval.rows[0].cells
hdr_cells[0].text = "User Story ID"
hdr_cells[1].text = "User Story Description"
hdr_cells[2].text = "Status"
for i in range(3):
    set_cell_background(hdr_cells[i], "1F4E79")
    set_cell_margins(hdr_cells[i], 120, 120, 150, 150)
    p = hdr_cells[i].paragraphs[0]
    p.runs[0].font.bold = True
    p.runs[0].font.color.rgb = RGBColor(255, 255, 255)

eval_data = [
    ("F-001", "Register Store Units with flexible constructors", "Completed"),
    ("F-002", "Lease Restaurant Outlet with commercial kitchen", "Completed"),
    ("F-003", "Calculate Rent & Invoicing via Leasable interface", "Completed"),
    ("F-004", "Enforce Capacity Constraints with custom exceptions", "Completed"),
    ("F-005", "Filter Units by Mall Wing using Predicates & Streams", "Completed"),
    ("F-006", "Categorize Lease Terms with switch pattern matching", "Completed"),
    ("F-007", "Generate Monthly Lease Ledger using records & arrays", "Completed"),
    ("T-001", "Sealed Class Hierarchy for StoreUnit", "Completed"),
    ("T-002", "Custom Immutable Domain Type with Defensive Copying", "Completed"),
    ("T-003", "Interface Evolution (Default, Private, Static methods)", "Completed"),
    ("T-004", "Varargs Batch Processing for Unit Registration", "Completed"),
    ("T-005", "Pattern Matching with Switch Expressions", "Completed"),
    ("T-006", "Robust Exception Hierarchy (Checked & Unchecked)", "Completed"),
    ("T-007", "Functional Stream Pipeline with Method References", "Completed"),
    ("T-008", "Flexible Constructor Bodies (Java 25 Preview)", "Completed")
]

for idx, (sid, sdesc, sstat) in enumerate(eval_data):
    row = table_eval.add_row()
    c0 = row.cells[0]
    c1 = row.cells[1]
    c2 = row.cells[2]
    c0.text = sid
    c1.text = sdesc
    c2.text = sstat
    
    bg_color = "F9FAFB" if idx % 2 == 1 else "FFFFFF"
    for c in [c0, c1, c2]:
        set_cell_background(c, bg_color)
        set_cell_margins(c, 80, 80, 120, 120)
        p = c.paragraphs[0]
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.space_before = Pt(2)
        p.runs[0].font.size = Pt(9.5)
        
    c0.paragraphs[0].runs[0].font.bold = True
    c0.paragraphs[0].runs[0].font.color.rgb = COLOR_PRIMARY
    c2.paragraphs[0].runs[0].font.bold = True
    c2.paragraphs[0].runs[0].font.color.rgb = RGBColor(34, 139, 34) # Green Completed

add_h2(doc, "4.2 Project Evaluation")
add_p(doc,
    "The development of the Mall Management System project provided a comprehensive and practical exploration of "
    "designing, structuring, and implementing an enterprise-grade application using Object-Oriented Programming (OOP) "
    "principles and modern Java features. All planned functional and technical user stories were successfully realized, "
    "with each component engineered specifically to demonstrate mastery of language capabilities in an authentic "
    "commercial scenario."
)
add_p(doc,
    "Essential OOP concepts—encapsulation, inheritance, polymorphism, abstraction, and interface-based design—were "
    "applied systematically across the domain model. By encapsulating state within StoreUnit and TenantProfile, the "
    "system ensures integrity while exposing expressive operations. Interface design was elevated beyond simple contracts "
    "through the inclusion of default, private, and static methods in Leasable, showcasing how modern interfaces reduce code "
    "duplication while preserving modularity. Sealed classes and pattern matching eliminated error-prone casting, providing "
    "compile-time exhaustiveness guarantees that heighten software reliability."
)
add_p(doc,
    "The inclusion of modern Java 17–25 features—including records, switch expressions with pattern guards, Local Variable "
    "Type Inference (var), and preview flexible constructor bodies—demonstrated how modern Java continues to evolve toward "
    "greater conciseness, developer productivity, and expressive power. Furthermore, dual exception hierarchies (checked "
    "MallCapacityExceededException versus unchecked InvalidLeaseTermException) and defensive copying ensured high runtime "
    "stability and architectural robustness."
)

add_h3(doc, "Enabling Java 25 in Eclipse / IDE")
add_p(doc, "To compile and execute Java 25 preview features—such as flexible constructor bodies—the development environment must be configured as follows:")

add_num(doc, "1.", "Install or Download JDK 25:")
add_bullet(doc, "Download the latest JDK 25 Early Access build from https://jdk.java.net/25/.")
add_bullet(doc, "Install or extract the JDK package onto the local workstation.")

add_num(doc, "2.", "Add JDK 25 to Eclipse / IDE:")
add_bullet(doc, "Navigate to Window > Preferences > Java > Installed JREs.")
add_bullet(doc, "Click Add... > Standard VM, browse to the JDK 25 installation directory, and set it as default.")

add_num(doc, "3.", "Enable Preview Features:")
add_bullet(doc, "Right-click the MallManagementProject > Properties > Java Compiler.")
add_bullet(doc, "Check 'Enable preview features for the compiler'.")
add_bullet(doc, "Ensure compiler compliance level is set to 25 and apply settings.")

doc.add_page_break()

# ==========================================
# 7. SECTION 5: CONCLUSION
# ==========================================
add_h1(doc, "5 Conclusion")
add_p(doc,
    "The Mall Management System project successfully demonstrates how a complex, real-world commercial leasing application "
    "can be designed and implemented using modern Java and robust object-oriented programming principles. By combining clean "
    "architecture, comprehensive exception handling, an interactive CLI, sealed inheritance hierarchies, and cutting-edge "
    "features (records, switch expressions, lambdas, and flexible constructors), the application serves as both an "
    "academically rigorous project and a model for production-grade software craftsmanship."
)

add_h2(doc, "5.1 Key Learnings")

add_h3(doc, "5.1.1 Strong Understanding of OOP Design")
add_p(doc,
    "Gained practical mastery of structuring an end-to-end commercial system using core OOP tenets: encapsulation, "
    "inheritance hierarchies, abstract classes, and interface-driven modularity."
)

add_h3(doc, "5.1.2 Practical Use of Java Fundamentals")
add_p(doc,
    "Deepened expertise in constructor chaining (this() and super()), method overloading, varargs, enums, arrays, and "
    "the core Java Collections and Date/Time APIs."
)

add_h3(doc, "5.1.3 Modern Java Features and Functional Programming")
add_p(doc,
    "Implemented functional stream pipelines with Predicate<T> lambdas and method references, paired with switch expressions "
    "and pattern matching for concise, declarative business logic."
)

add_h3(doc, "5.1.4 Robust Error Handling Through Custom Exceptions")
add_p(doc,
    "Designed and applied checked exceptions (MallCapacityExceededException) and unchecked exceptions (InvalidLeaseTermException) "
    "to protect runtime integrity and provide user-friendly error recovery."
)

add_h3(doc, "5.1.5 Immutable and Defensive Programming Techniques")
add_p(doc,
    "Applied defensive copying and Java records (LeaseReceipt) alongside custom immutable classes (TenantProfile) to "
    "eliminate unintended side-effects and preserve financial audit integrity."
)

add_h3(doc, "5.1.6 Enhanced Architectural and CLI Design Skills")
add_p(doc,
    "Developed an intuitive, menu-driven command-line interface featuring Java text blocks, sealed class bounds, and "
    "clean separation of domain logic from presentation."
)

add_h2(doc, "5.2 Future Enhancements")

add_h3(doc, "5.2.1 Data Persistence and Reporting")
add_p(doc,
    "Integrate persistent relational database storage (PostgreSQL, SQLite, or H2) using JDBC or JPA/Hibernate to preserve "
    "leased unit records permanently and export automated monthly PDF/CSV financial ledgers."
)

add_h3(doc, "5.2.2 Advanced User Interface and Access Control")
add_p(doc,
    "Upgrade the console interface to a modern JavaFX desktop graphical dashboard or a Spring Boot REST web application, "
    "introducing role-based authentication (Mall Administrator, Leasing Agent, Auditor)."
)

add_h3(doc, "5.2.3 Version Tracking and Automation")
add_p(doc,
    "Implement comprehensive audit logging for contract amendments, automated lease expiration alerts, and a full JUnit 5 "
    "and Mockito test suite for automated CI/CD validation."
)

add_h2(doc, "5.3 Summary")
add_p(doc,
    "In conclusion, the Mall Management System fulfills all its functional and technical requirements while showcasing the "
    "power and elegance of modern Java. With its clean domain model, resilient error handling, and forward-looking adoption "
    "of modern language enhancements, the project establishes a solid foundation for enterprise commercial property management."
)

# Save document
doc.save(DOCX_PATH)
print(f"Report generated successfully at: {DOCX_PATH}")
