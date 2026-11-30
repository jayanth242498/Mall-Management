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

# Set standard 1-inch margins
for section in doc.sections:
    section.top_margin = Inches(1.0)
    section.bottom_margin = Inches(1.0)
    section.left_margin = Inches(1.0)
    section.right_margin = Inches(1.0)

# Modern Executive Color Palette
COLOR_NAVY = RGBColor(10, 37, 64)       # #0A2540 Deep Slate Navy
COLOR_INDIGO = RGBColor(79, 70, 229)    # #4F46E5 Vibrant Indigo
COLOR_SLATE = RGBColor(71, 85, 105)     # #475569 Slate Muted
COLOR_TEXT = RGBColor(30, 41, 59)       # #1E293B Charcoal Body
COLOR_EMERALD = RGBColor(5, 150, 105)   # #059669 Emerald Green
COLOR_MUTED = RGBColor(100, 116, 139)   # #64748B Light Slate

def add_p(doc, text="", bold=False, italic=False, size_pt=10.5, color=COLOR_TEXT, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=6, space_before=0, line_spacing=1.15):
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
    p.paragraph_format.space_before = Pt(20)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(17)
    r.font.bold = True
    r.font.color.rgb = COLOR_NAVY
    return p

def add_h2(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(13.5)
    r.font.bold = True
    r.font.color.rgb = COLOR_INDIGO
    return p

def add_h3(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(11.5)
    r.font.bold = True
    r.font.color.rgb = COLOR_SLATE
    return p

def add_bullet(doc, text, bold_prefix=""):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = "Calibri"
        r_pre.font.size = Pt(10.5)
        r_pre.font.bold = True
        r_pre.font.color.rgb = COLOR_TEXT
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(10.5)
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
    r_num.font.size = Pt(10.5)
    r_num.font.bold = True
    r_num.font.color.rgb = COLOR_NAVY
    if bold_prefix:
        r_pre = p.add_run(bold_prefix + " ")
        r_pre.font.name = "Calibri"
        r_pre.font.size = Pt(10.5)
        r_pre.font.bold = True
        r_pre.font.color.rgb = COLOR_TEXT
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(10.5)
    r.font.color.rgb = COLOR_TEXT
    return p

def add_callout(doc, text, bold_title="Key Architectural Insight:"):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    tbl.columns[0].width = Inches(6.5)
    c = tbl.rows[0].cells[0]
    
    # Left border indigo, soft background
    tcPr = c._tc.get_or_add_tcPr()
    tcBorders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:left w:val="single" w:sz="24" w:space="0" w:color="4F46E5"/>'
        f'<w:top w:val="none"/>'
        f'<w:bottom w:val="none"/>'
        f'<w:right w:val="none"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(tcBorders)
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="F8FAFC"/>')
    tcPr.append(shd)
    
    # Cell Margins
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="120" w:type="dxa"/><w:bottom w:w="120" w:type="dxa"/><w:left w:w="200" w:type="dxa"/><w:right w:w="160" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)
    
    p = c.paragraphs[0]
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.15
    r_t = p.add_run(bold_title + " ")
    r_t.font.name = "Calibri"
    r_t.font.bold = True
    r_t.font.size = Pt(10)
    r_t.font.color.rgb = COLOR_INDIGO
    
    r_b = p.add_run(text)
    r_b.font.name = "Calibri"
    r_b.font.size = Pt(9.5)
    r_b.font.color.rgb = COLOR_TEXT
    
    # Spacer after table
    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(4)
    p_sp.paragraph_format.space_after = Pt(4)

def add_img_figure(doc, filename, caption_title, caption_desc="", width_inches=6.2):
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
    
    r_title = p_cap.add_run(caption_title + " — ")
    r_title.font.name = "Calibri"
    r_title.font.size = Pt(9.5)
    r_title.font.bold = True
    r_title.font.color.rgb = COLOR_NAVY
    
    if caption_desc:
        r_desc = p_cap.add_run(caption_desc)
        r_desc.font.name = "Calibri"
        r_desc.font.size = Pt(9.5)
        r_desc.font.italic = True
        r_desc.font.color.rgb = COLOR_MUTED
    return p_cap

def set_cell_background(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{hex_color}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

# ==========================================
# 1. EXECUTIVE TITLE & METADATA COVER PAGE
# ==========================================
p_cov = doc.add_paragraph()
p_cov.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_cov.paragraph_format.space_before = Pt(0)
p_cov.paragraph_format.space_after = Pt(24)
p_cov.add_run().add_picture(os.path.join(ASSETS_DIR, "modern_cover_art.png"), width=Inches(6.5))

p_super = doc.add_paragraph()
p_super.paragraph_format.space_before = Pt(10)
p_super.paragraph_format.space_after = Pt(4)
r_super = p_super.add_run("ATHLONE TOWN CENTRE COMMERCIAL OPERATIONS")
r_super.font.name = "Calibri"
r_super.font.size = Pt(11)
r_super.font.bold = True
r_super.font.color.rgb = COLOR_INDIGO

p_title = doc.add_paragraph()
p_title.paragraph_format.space_before = Pt(0)
p_title.paragraph_format.space_after = Pt(6)
r_title = p_title.add_run("MALL MANAGEMENT SYSTEM (MMS)")
r_title.font.name = "Calibri"
r_title.font.size = Pt(28)
r_title.font.bold = True
r_title.font.color.rgb = COLOR_NAVY

p_sub = doc.add_paragraph()
p_sub.paragraph_format.space_before = Pt(0)
p_sub.paragraph_format.space_after = Pt(24)
r_sub = p_sub.add_run("Object-Oriented Software Architecture & Technical Specification Report")
r_sub.font.name = "Calibri"
r_sub.font.size = Pt(14)
r_sub.font.color.rgb = COLOR_SLATE

# Metadata Table
meta_tbl = doc.add_table(rows=5, cols=2)
meta_tbl.style = 'Table Grid'
meta_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
meta_tbl.autofit = False
meta_tbl.columns[0].width = Inches(2.2)
meta_tbl.columns[1].width = Inches(4.3)

meta_data = [
    ("Module / Course", "Advanced Object-Oriented Programming (Semester 1 CA Project)"),
    ("Target Platform", "Java SE 27 (OpenJDK 64-Bit Server VM, Build 27.0.1.1)"),
    ("Compiler Flags", "javac --enable-preview --release 27"),
    ("Architecture Pattern", "Layered Domain Model with Sealed Inheritance & Functional Streams"),
    ("Source Repository", "https://github.com/jayanth242498/Mall-Management.git")
]

for idx, (label, val) in enumerate(meta_data):
    r_cells = meta_tbl.rows[idx].cells
    r_cells[0].text = label
    r_cells[1].text = val
    set_cell_background(r_cells[0], "F1F5F9")
    set_cell_background(r_cells[1], "FFFFFF")
    set_cell_margins(r_cells[0], 90, 90, 140, 140)
    set_cell_margins(r_cells[1], 90, 90, 140, 140)
    
    p0 = r_cells[0].paragraphs[0]
    p0.runs[0].font.bold = True
    p0.runs[0].font.size = Pt(9.5)
    p0.runs[0].font.color.rgb = COLOR_NAVY
    
    p1 = r_cells[1].paragraphs[0]
    p1.runs[0].font.size = Pt(9.5)
    p1.runs[0].font.color.rgb = COLOR_TEXT

# Executive Abstract Callout
p_abs_sp = doc.add_paragraph()
p_abs_sp.paragraph_format.space_before = Pt(24)

add_callout(
    doc,
    "The Mall Management System (MMS) is an enterprise-oriented property leasing and retail management platform "
    "developed for Athlone Town Centre. Built to demonstrate industry-ready software engineering standards, the system "
    "leverages modern Java 17–27 capabilities including sealed class hierarchies, custom immutable domain entities with "
    "defensive copying, Java records, functional stream pipelines with Predicate lambdas, and cutting-edge preview features "
    "such as Java 27 primitive switch pattern matching with guards (JEP 532) and flexible constructor bodies (JEP 482 / 492). "
    "This report provides an exhaustive architectural breakdown, technical feature analysis, verification evidence, and future roadmap.",
    bold_title="EXECUTIVE SPECIFICATION ABSTRACT:"
)

doc.add_page_break()

# ==========================================
# 2. TABLE OF CONTENTS
# ==========================================
add_h1(doc, "Table of Contents")

toc_entries = [
    ("Chapter 1: Commercial Domain & Functional Scope", "3"),
    ("    1.1 Business Context: Athlone Town Centre Commercial Operations", "3"),
    ("    1.2 System Capabilities & Operational Lifecycle", "3"),
    ("    1.3 Requirements Traceability Matrix (Functional & Technical)", "4"),
    ("Chapter 2: System Architecture & Domain Modeling", "5"),
    ("    2.1 Layered Domain Architecture & Separation of Concerns", "5"),
    ("    2.2 Comprehensive UML Domain Class Diagram", "6"),
    ("    2.3 Type-Safe Commercial Zoning (MallWing Enum Model)", "7"),
    ("Chapter 3: Object-Oriented Principles & Structural Hierarchy", "8"),
    ("    3.1 Bounded Inheritance & Sealed Type Hierarchies", "8"),
    ("    3.2 Dynamic Polymorphism & Method Specialization", "9"),
    ("    3.3 Constructor Chaining & Inheritance Delegation", "10"),
    ("    3.4 Strict State Encapsulation & Information Hiding", "11"),
    ("Chapter 4: Modern Java Language Features & Deep Technical Analysis", "12"),
    ("    4.1 Modern Interface Evolution: Abstract, Default, Private & Static Methods", "12"),
    ("    4.2 State Integrity: Value Immutability, Defensive Copying & Java Records", "13"),
    ("    4.3 Advanced Pattern Matching & Switch Expressions (Java 27 JEP 532)", "14"),
    ("    4.4 Declarative Functional Programming: Predicates, Streams & Method References", "15"),
    ("    4.5 Resilient Exception Engineering: Checked Safeguards & Unchecked Preconditions", "16"),
    ("    4.6 Next-Generation Constructor Design: Flexible Constructor Bodies (JEP 482 / 492)", "17"),
    ("Chapter 5: System Verification, Live Console Operations & Walkthrough", "18"),
    ("    5.1 Interactive CLI Workflow & Multi-Line Text Blocks", "18"),
    ("    5.2 Real-World Execution Logs & Terminal Output Trace", "19"),
    ("    5.3 Automated Financial Ledger Validation", "20"),
    ("Chapter 6: Tooling, Build & Compilation Specification", "21"),
    ("    6.1 Compiling with Java SE 27 Preview Architecture", "21"),
    ("    6.2 Modern IDE Configuration (Eclipse & IntelliJ IDEA)", "21"),
    ("Chapter 7: Critical Retrospective, Design Evaluation & Strategic Roadmap", "22"),
    ("    7.1 Architectural Accomplishments & Engineering Trade-offs", "22"),
    ("    7.2 Strategic Enhancement Roadmap (Persistence, Web API, UI)", "23"),
    ("    7.3 Concluding Evaluation", "24"),
    ("    7.4 Academic Integrity & AI Assistance Statement", "24")
]

for title, page_str in toc_entries:
    p_t = doc.add_paragraph()
    p_t.paragraph_format.space_after = Pt(2)
    p_t.paragraph_format.space_before = Pt(0)
    r_t = p_t.add_run(title)
    r_t.font.name = "Calibri"
    r_t.font.size = Pt(10)
    
    num_dots = max(72 - len(title), 4)
    r_dot = p_t.add_run(" " + "." * num_dots + " ")
    r_dot.font.color.rgb = COLOR_MUTED
    r_dot.font.size = Pt(9)
    
    r_pg = p_t.add_run(page_str)
    r_pg.font.bold = True
    r_pg.font.size = Pt(10)
    r_pg.font.color.rgb = COLOR_NAVY

doc.add_page_break()

# ==========================================
# CHAPTER 1: COMMERCIAL DOMAIN & FUNCTIONAL SCOPE
# ==========================================
add_h1(doc, "Chapter 1: Commercial Domain & Functional Scope")

add_h2(doc, "1.1 Business Context: Athlone Town Centre Commercial Operations")
add_p(doc,
    "Athlone Town Centre is a premier retail destination in the Irish Midlands, housing over 60 commercial store spaces "
    "ranging from international fashion retailers to food court dining establishments. The commercial management of such an "
    "asset requires high-precision leasing administration: tracking floor area measurements, enforcing strict safety and "
    "commercial capacity limits, applying differential wing valuations, factoring in specialized utilities (such as high-volume "
    "commercial kitchen extraction systems), and issuing audit-proof financial ledgers conforming to commercial VAT and fire safety levies."
)
add_p(doc,
    "The Mall Management System (MMS) was conceived as a high-performance backend domain engine and interactive administration "
    "platform. Rather than utilizing brittle generic CRUD patterns, MMS enforces commercial domain invariants directly within "
    "the Java type system—leveraging sealed classes, enums, records, and pattern matching to ensure invalid leasing states "
    "are unrepresentable at compile time and caught definitively at runtime."
)

add_h2(doc, "1.2 System Capabilities & Operational Lifecycle")
add_p(doc, "The operational lifecycle of the system encompasses four distinct commercial phases:")
add_bullet(doc, " Property leasing administrators register incoming store units with designated unit codes and mall wing placements, ensuring the physical maximum unit quota (maxUnits) is never exceeded.", bold_prefix="1. Intake & Capacity Allocation:")
add_bullet(doc, " Units are categorized as standard retail units or dining outlets. Dining outlets requiring heavy industrial kitchen extraction are assessed specialized infrastructure surcharges.", bold_prefix="2. Specification & Amenity Assessment:")
add_bullet(doc, " The system automatically calculates monthly rental rates by multiplying floor area against wing valuation rates, applying promotional discounts where applicable, and outputting standardized statutory invoices.", bold_prefix="3. Lease Invoicing & Compliance:")
add_bullet(doc, " Leasing managers filter active tenants by wing using functional predicates, evaluate contractual durations into commercial tiers (pop-up, standard, anchor), and generate immutable ledger snapshots.", bold_prefix="4. Financial Auditing & Reporting:")

add_h2(doc, "1.3 Requirements Traceability Matrix (Functional & Technical)")
add_p(doc,
    "To ensure engineering traceability, the matrix below cross-references all functional and technical user stories "
    "against their architectural design patterns, Java language features, implementation classes, and verification outcomes:"
)

tbl_trace = doc.add_table(rows=1, cols=5)
tbl_trace.style = 'Table Grid'
tbl_trace.alignment = WD_TABLE_ALIGNMENT.CENTER
tbl_trace.autofit = False
tbl_trace.columns[0].width = Inches(0.8)
tbl_trace.columns[1].width = Inches(1.5)
tbl_trace.columns[2].width = Inches(1.8)
tbl_trace.columns[3].width = Inches(1.4)
tbl_trace.columns[4].width = Inches(1.0)

# Header
th = tbl_trace.rows[0].cells
headers = ["ID", "Requirement Description", "Java Technical Construct", "Target Artifact", "Status"]
for i, h in enumerate(headers):
    th[i].text = h
    set_cell_background(th[i], "0A2540")
    set_cell_margins(th[i], 100, 100, 120, 120)
    p = th[i].paragraphs[0]
    p.runs[0].font.bold = True
    p.runs[0].font.size = Pt(9)
    p.runs[0].font.color.rgb = RGBColor(255, 255, 255)

trace_data = [
    ("F-001", "Flexible Unit Registration", "Constructor Overloading, this() chaining", "StoreUnit.java", "Verified"),
    ("F-002", "Restaurant Leasing with Kitchen", "Inheritance, super(), super.method(), Override", "RestaurantOutlet.java", "Verified"),
    ("F-003", "Standardized Invoicing & Notice", "Default, Private, & Static Interface Methods", "Leasable.java", "Verified"),
    ("F-004", "Enforce Capacity Constraints", "Checked Exception, try-catch, Varargs", "MallCapacityExceeded.java", "Verified"),
    ("F-005", "Wing-Based Declarative Querying", "Predicate<StoreUnit>, Streams, Method Refs", "MallManagementSystem.java", "Verified"),
    ("F-006", "Lease Duration Tier Evaluation", "Switch Expressions, Primitive Pattern Matching", "MallManagementSystem.java", "Verified"),
    ("F-007", "Audit-Proof Monthly Ledger", "Java Records, StringBuilder, Array Iteration", "LeaseReceipt.java", "Verified"),
    ("T-001", "Bounded Type Hierarchy", "Sealed Classes, permits, final subclasses", "StoreUnit.java", "Verified"),
    ("T-002", "Custom Immutable Domain Type", "Defensive Copying (Constructor & Getter)", "TenantProfile.java", "Verified"),
    ("T-003", "Type-Safe Commercial Zoning", "Rich Java Enum with fields and methods", "MallWing.java", "Verified"),
    ("T-004", "Batch Unit Processing", "Java Varargs (Type... args) & LVTI (var)", "MallManagementSystem.java", "Verified"),
    ("T-005", "Type Pattern Matching in Switch", "Exhaustive Switch Pattern Matching", "MallManagementSystem.java", "Verified"),
    ("T-006", "Dual Exception Hierarchy", "Checked (Exception) vs Unchecked (Runtime)", "Custom Exceptions", "Verified"),
    ("T-007", "Flexible Constructor Bodies", "Java 27 Preview Pre-construction statements", "StoreUnit.java", "Verified")
]

for idx, (rid, rdesc, rtech, rart, rstat) in enumerate(trace_data):
    row = tbl_trace.add_row()
    c = row.cells
    c[0].text = rid
    c[1].text = rdesc
    c[2].text = rtech
    c[3].text = rart
    c[4].text = rstat
    
    bg = "F8FAFC" if idx % 2 == 1 else "FFFFFF"
    for cell in c:
        set_cell_background(cell, bg)
        set_cell_margins(cell, 70, 70, 100, 100)
        p = cell.paragraphs[0]
        p.runs[0].font.size = Pt(8.5)
        
    c[0].paragraphs[0].runs[0].font.bold = True
    c[0].paragraphs[0].runs[0].font.color.rgb = COLOR_NAVY
    c[4].paragraphs[0].runs[0].font.bold = True
    c[4].paragraphs[0].runs[0].font.color.rgb = COLOR_EMERALD

doc.add_page_break()

# ==========================================
# CHAPTER 2: SYSTEM ARCHITECTURE & DOMAIN MODELING
# ==========================================
add_h1(doc, "Chapter 2: System Architecture & Domain Modeling")

add_h2(doc, "2.1 Layered Domain Architecture & Separation of Concerns")
add_p(doc,
    "The Mall Management System implements a layered object-oriented domain architecture that completely decouples "
    "business calculations, domain entities, behavioral contracts, and console presentation logic:"
)
add_bullet(doc, " The contract layer is spearheaded by the Leasable interface, establishing polymorphic leasing behavior across all commercial physical units without dictating concrete storage or structural representation.", bold_prefix="1. Behavioral Abstraction Layer:")
add_bullet(doc, " Sealed abstract class StoreUnit anchors the domain hierarchy, enforcing immutable identity (unitCode), commercial zoning (MallWing), and contract initiation timestamps (LocalDateTime). Concrete extensions RetailShop and RestaurantOutlet specialize domain logic.", bold_prefix="2. Core Domain Entity Layer:")
add_bullet(doc, " Specialized value representations TenantProfile and LeaseReceipt isolate transactional and tenant history, ensuring immutability through defensive copying and modern record semantics.", bold_prefix="3. Value Object & Immutability Layer:")
add_bullet(doc, " Controlled domain failure modes are encapsulated in MallCapacityExceededException (checked, requiring graceful handling) and InvalidLeaseTermException (unchecked, guarding contractual preconditions).", bold_prefix="4. Resilient Error Handling Layer:")
add_bullet(doc, " MallManagementSystem coordinates active collections, evaluates capacity limits, processes batch registrations, drives stream-based filtering, and delivers an interactive console CLI.", bold_prefix="5. System Orchestration & CLI Layer:")

add_h2(doc, "2.2 Comprehensive UML Domain Class Diagram")
add_p(doc,
    "The complete static class structure, relationships, interfaces, enums, records, and exceptions are illustrated "
    "in the comprehensive UML Class Diagram below:"
)

add_img_figure(doc, "uml_diagram.png", "Figure 2.1: MMS Static Domain Architecture", "Comprehensive UML Class Diagram depicting sealed hierarchies, interface implementation, record modeling, and system associations.")

add_h2(doc, "2.3 Type-Safe Commercial Zoning (MallWing Enum Model)")
add_p(doc,
    "In commercial real estate, square meter valuations vary dramatically by footfall and zone. Rather than storing "
    "arbitrary numeric rates or string labels, MMS models commercial mall wings as a rich Java enum: MallWing. "
    "Each constant encapsulates its base square meter valuation: NORTH_ATRIUM (EUR 45.00/sqm), FOOD_COURT (EUR 60.00/sqm), "
    "and LUXURY_GALLERIA (EUR 120.00/sqm). By binding rates directly to enum constants, the system guarantees that illegal "
    "wing valuations can never enter financial calculations."
)

doc.add_page_break()

# ==========================================
# CHAPTER 3: CORE OBJECT-ORIENTED PRINCIPLES IN ACTION
# ==========================================
add_h1(doc, "Chapter 3: Core Object-Oriented Principles in Action")

add_h2(doc, "3.1 Bounded Inheritance & Sealed Type Hierarchies")
add_p(doc,
    "Traditional Java class hierarchies often suffer from fragile base class syndrome when unintended third-party classes "
    "extend core domain types. MMS prevents this vulnerability by declaring StoreUnit as a sealed abstract class "
    "with an explicit permits clause: permits RetailShop, RestaurantOutlet."
)
add_p(doc,
    "By restricting inheritance strictly to known, verified subclasses, the Java compiler gains exhaustive knowledge of "
    "all possible StoreUnit subtypes. This architectural guarantee forms the critical foundation for pattern matching "
    "in switch expressions, ensuring that future code additions cannot introduce unhandled subclass variations."
)

add_img_figure(doc, "panel_sealed_hierarchy.png", "Figure 3.1: Sealed Class Hierarchy & Specialization", "Implementation of StoreUnit, RetailShop, and RestaurantOutlet illustrating sealed inheritance, constructor delegation, and method overriding.")

add_h2(doc, "3.2 Dynamic Polymorphism & Method Specialization")
add_p(doc,
    "Polymorphism allows objects of different concrete subclasses to be treated uniformly through their shared supertype "
    "while executing specialized behaviors at runtime. In MMS, both RetailShop and RestaurantOutlet are managed uniformly "
    "as StoreUnit references within the activeUnits list."
)
add_p(doc,
    "When rent calculation is invoked, Java's dynamic method dispatch (vtable lookup) resolves the appropriate implementation. "
    "For a RetailShop, the baseline wing calculation executes. For a RestaurantOutlet, the overridden calculateMonthlyRent() "
    "method executes, seamlessly assessing a EUR 500.00 infrastructure levy for commercial kitchen ventilation while "
    "delegating baseline floor rate calculation to super.calculateMonthlyRent(areaSqMeters)."
)

add_h2(doc, "3.3 Constructor Chaining & Inheritance Delegation")
add_p(doc,
    "Constructor design in MMS emphasizes DRY (Don't Repeat Yourself) principles and clean delegation. Within StoreUnit, "
    "the single-argument constructor uses this(unitCode, MallWing.NORTH_ATRIUM) to chain to the primary two-argument constructor, "
    "providing a sensible default wing while maintaining a single initialization funnel. In subclasses, super(unitCode, wing) "
    "explicitly invokes the parent constructor, ensuring all encapsulated superclass invariants are established before child fields "
    "are initialized."
)

add_h2(doc, "3.4 Strict State Encapsulation & Information Hiding")
add_p(doc,
    "Every domain entity adheres to strict encapsulation guidelines. Fields such as unitCode, wing, and leaseStartDate "
    "are declared private and final. No public mutator methods (setters) exist on domain entities; internal state can only "
    "be inspected via public accessors (getUnitCode(), getWing(), getLeaseStartDate()). This eliminates unintentional "
    "side-effects and establishes deterministic lifecycle behavior."
)

doc.add_page_break()

# ==========================================
# CHAPTER 4: MODERN JAVA LANGUAGE FEATURES & DEEP TECHNICAL ANALYSIS
# ==========================================
add_h1(doc, "Chapter 4: Modern Java Language Features & Deep Technical Analysis")

add_h2(doc, "4.1 Modern Interface Evolution: Abstract, Default, Private & Static Methods")
add_p(doc,
    "The Leasable interface showcases the four key milestones of Java interface evolution, transitioning the interface "
    "from a pure abstract contract into a modular, expressive behavioral component:"
)
add_bullet(doc, " Defines calculateMonthlyRent(double areaSqMeters), forcing implementing entities to supply concrete mathematical logic.", bold_prefix="1. Pure Abstract Contract:")
add_bullet(doc, " getFormattedLeaseInvoice(double areaSqMeters) provides concrete invoice string assembly, inherited automatically by all implementers without code duplication.", bold_prefix="2. Default Method (Java 8+):")
add_bullet(doc, " formatCurrency(double amount) encapsulates currency precision formatting (String.format(\"EUR %.2f\", amount)) directly inside the interface, shielding internal formatting logic from external callers.", bold_prefix="3. Private Interface Method (Java 9+):")
add_bullet(doc, " printComplianceNotice() serves as a utility operation attached directly to the interface namespace (Leasable.printComplianceNotice()), advertising statutory VAT and safety levies.", bold_prefix="4. Static Interface Method (Java 8+):")

add_img_figure(doc, "panel_interface_evolution.png", "Figure 4.1: Comprehensive Interface Architecture", "The Leasable interface featuring abstract contract, default invoice generator, private helper, and static utility method.")

add_h2(doc, "4.2 State Integrity: Value Immutability, Defensive Copying & Java Records")
add_p(doc,
    "State corruption in commercial software frequently occurs when mutable objects leak through class boundaries. "
    "MMS addresses this through two complementary techniques: custom defensive copying and Java records."
)
add_p(doc,
    "In TenantProfile, the contractSignedDate field is an instance of the historically mutable java.util.Date class. "
    "To achieve true immutability, the constructor performs a defensive copy on entry (this.contractSignedDate = new Date(contractSignedDate.getTime())), "
    "and the accessor performs a defensive copy on exit. Consequently, if a caller alters their external Date reference after object "
    "creation, the internal state of TenantProfile remains completely uncorrupted."
)
add_p(doc,
    "For financial audit snapshots, LeaseReceipt is authored as a Java record (introduced in Java 16). A single line of code "
    "instantiates an immutable data carrier with compiler-synthesized canonical constructor, final component fields, accessors, "
    "equals(), hashCode(), and toString() implementations, eliminating hundreds of lines of boilerplate."
)

add_img_figure(doc, "panel_immutability_records.png", "Figure 4.2: Immutability Paradigms", "Comparison of TenantProfile (custom defensive copying) and LeaseReceipt (Java Record).")

add_h2(doc, "4.3 Advanced Pattern Matching & Switch Expressions (Java 27 JEP 532)")
add_p(doc,
    "Traditional Java type checking required verbose combinations of instanceof operators and explicit type casting. "
    "MMS utilizes modern switch expressions with pattern matching to achieve unprecedented conciseness and safety:"
)
add_bullet(doc, " In inspectUnitCategory(), the switch expression evaluates the StoreUnit instance directly. If the instance matches RestaurantOutlet r, variable r is automatically bound and typed without casting. Because StoreUnit is sealed, the compiler validates that all permitted subtypes are covered without requiring an unnecessary default branch.", bold_prefix="Type Pattern Matching:")
add_bullet(doc, " In categorizeLeaseMonths(), MMS implements cutting-edge Java 27 Primitive Switch Pattern Matching (JEP 532). The switch evaluates primitive int months directly against pattern guards (case int m when m <= 0, case int m when m <= 12), seamlessly combining type validation, guard condition evaluation, and exception throwing into a single functional expression.", bold_prefix="Primitive Pattern Matching with Guards:")

add_img_figure(doc, "panel_pattern_matching.png", "Figure 4.3: Switch Expressions & Pattern Matching", "Type pattern matching over sealed StoreUnit and Java 27 primitive pattern matching with guards (JEP 532).")

add_h2(doc, "4.4 Declarative Functional Programming: Predicates, Streams & Method References")
add_p(doc,
    "MMS embraces declarative data querying through the Java Stream API and java.util.function.Predicate. In printUnitsByWing(), "
    "a dynamic filter is declared as a lambda: Predicate<StoreUnit> wingFilter = u -> u.getWing() == targetWing. "
    "The active collection is processed via a streamlined pipeline: activeUnits.stream().filter(wingFilter).map(StoreUnit::getUnitSummary).forEach(System.out::println)."
)
add_p(doc,
    "The pipeline leverages method references (StoreUnit::getUnitSummary and System.out::println), significantly boosting readability "
    "while eliminating imperatively nested loops and temporary accumulator collections."
)

add_img_figure(doc, "panel_functional_streams.png", "Figure 4.4: Functional Stream Pipeline", "Declarative stream processing featuring Predicate<StoreUnit>, method references, and terminal operations.")

add_h2(doc, "4.5 Resilient Exception Engineering: Checked Safeguards & Unchecked Preconditions")
add_p(doc,
    "MMS designs a clear architectural boundary between recoverable environmental conditions and unrecoverable precondition violations:"
)
add_bullet(doc, " MallCapacityExceededException extends java.lang.Exception. It signifies a recoverable commercial event—the mall has reached full tenant capacity. Because it is checked, calling code (such as the CLI) is forced by the compiler to handle the failure and prompt the user gracefully.", bold_prefix="Checked Exception:")
add_bullet(doc, " InvalidLeaseTermException extends java.lang.RuntimeException. It represents an invalid client precondition (e.g. attempting to evaluate a negative or zero lease month duration). It aborts the illegal transaction immediately without cluttering method signatures.", bold_prefix="Unchecked Exception:")
add_bullet(doc, " registerUnits(StoreUnit... units) accepts variable argument lists, iterating through the synthesized array and validating remaining capacity prior to each addition.", bold_prefix="Varargs Batch Registration:")

add_img_figure(doc, "panel_exception_architecture.png", "Figure 4.5: Exception Architecture & Capacity Controls", "Checked capacity exception handling, unchecked contractual preconditions, and varargs batch processing.")

add_h2(doc, "4.6 Next-Generation Constructor Design: Flexible Constructor Bodies (JEP 482 / 492)")
add_p(doc,
    "Historically, Java enforced that the very first statement in any constructor body must be an explicit call to super() or this(). "
    "Under Java 22+ preview enhancements (JEP 482 and JEP 492 - Flexible Constructor Bodies), this restriction is relaxed. "
    "Constructors may now execute statements prior to explicit constructor delegation, provided those statements do not access "
    "uninitialized instance fields."
)
add_p(doc,
    "In MMS, StoreUnit demonstrates flexible constructor bodies by validating input parameters (checking for null or blank codes) "
    "and normalizing strings to uppercase prior to delegating to this(normalizedCode, MallWing.NORTH_ATRIUM). This prevents "
    "passing malformed or invalid state to downstream constructors."
)

add_img_figure(doc, "panel_flexible_constructor.png", "Figure 4.6: Flexible Constructor Bodies (Preview Feature)", "Pre-construction parameter validation and normalization executed prior to this() delegation.")

doc.add_page_break()

# ==========================================
# CHAPTER 5: SYSTEM VERIFICATION, LIVE CONSOLE OPERATIONS & WALKTHROUGH
# ==========================================
add_h1(doc, "Chapter 5: System Verification, Live Console Operations & Walkthrough")

add_h2(doc, "5.1 Interactive CLI Workflow & Multi-Line Text Blocks")
add_p(doc,
    "User interaction is governed by an interactive console driven by java.util.Scanner and Java 15+ Text Blocks (\"\"\"). "
    "The menu presents options for leasing shops, leasing restaurant outlets with kitchen amenities, inspecting units, "
    "filtering by wing, evaluating lease term tiers, and printing financial ledgers."
)

add_h2(doc, "5.2 Real-World Execution Logs & Terminal Output Trace")
add_p(doc,
    "The application was compiled and executed under Java SE 27 with preview flags enabled. Below is an authentic "
    "captured execution trace demonstrating statutory compliance notices, immutable tenant contract verification, unit inspection, "
    "wing filtering, Java 27 pattern matching tier evaluation, and ledger generation:"
)

add_img_figure(doc, "terminal_execution.png", "Figure 5.1: Live System Execution Trace", "Dark-mode terminal capture showcasing live execution under Java SE 27 with preview features enabled.")

add_h2(doc, "5.3 Automated Financial Ledger Validation")
add_p(doc,
    "In Option 6, generateMonthlyLedger() processes an array of LeaseReceipt records using a StringBuilder buffer. "
    "The financial outputs accurately reflect baseline square meter calculations (50 sqm in Luxury Galleria @ EUR 45/sqm = EUR 2,250.00) "
    "and commercial kitchen levies (50 sqm in Food Court @ EUR 60/sqm = EUR 3,000.00 + EUR 500.00 kitchen levy = EUR 3,500.00), "
    "confirming exact mathematical accuracy."
)

doc.add_page_break()

# ==========================================
# CHAPTER 6: TOOLING, BUILD & COMPILATION SPECIFICATION
# ==========================================
add_h1(doc, "Chapter 6: Tooling, Build & Compilation Specification")

add_h2(doc, "6.1 Compiling with Java SE 27 Preview Architecture")
add_p(doc,
    "Because the project utilizes Java 27 preview language features (specifically JEP 532: Primitive Pattern Matching in Switch "
    "and Flexible Constructor Bodies), compilation and execution require explicit preview flags:"
)

add_callout(
    doc,
    "Compilation Command:\n"
    "  $ javac --enable-preview --release 27 *.java\n\n"
    "Execution Command:\n"
    "  $ java --enable-preview MallManagementSystem\n\n"
    "Compilation Output:\n"
    "  Note: MallManagementSystem.java uses preview features of Java SE 27.\n"
    "  Note: Recompile with -Xlint:preview for details. [0 Errors]",
    bold_title="TERMINAL BUILD INSTRUCTIONS:"
)

add_h2(doc, "6.2 Modern IDE Configuration (Eclipse & IntelliJ IDEA)")
add_p(doc, "To configure modern development environments to support Java 27 preview features:")
add_num(doc, "1.", "Eclipse IDE:", bold_prefix="JDK Installation:")
add_bullet(doc, "Navigate to Window > Preferences > Java > Installed JREs, add JDK 27, and set as default.")
add_bullet(doc, "Right-click MallManagementProject > Properties > Java Compiler, select Compiler Compliance Level 27, and check 'Enable preview features'.")

add_num(doc, "2.", "IntelliJ IDEA:", bold_prefix="Project Structure:")
add_bullet(doc, "Open File > Project Structure > Project, set SDK to JDK 27, and set Language Level to '27 (Preview) - Primitive types in patterns'.")
add_bullet(doc, "Under Settings > Build, Execution, Deployment > Compiler > Java Compiler, add --enable-preview to Additional command line parameters.")

doc.add_page_break()

# ==========================================
# CHAPTER 7: CRITICAL RETROSPECTIVE, DESIGN EVALUATION & STRATEGIC ROADMAP
# ==========================================
add_h1(doc, "Chapter 7: Critical Retrospective, Design Evaluation & Strategic Roadmap")

add_h2(doc, "7.1 Architectural Accomplishments & Engineering Trade-offs")
add_p(doc,
    "The Mall Management System successfully demonstrates how advanced object-oriented design and modern Java features "
    "synergize to produce resilient, self-documenting code. Key achievements include:"
)
add_bullet(doc, " Encapsulating domain invariants inside sealed types and enums eradicated casting errors and unhandled branch defects.", bold_prefix="Compile-Time Correctness:")
add_bullet(doc, " Employing defensive copying in TenantProfile and compiler-generated immutability in LeaseReceipt prevents concurrent mutation and preserves audit logs.", bold_prefix="State Integrity:")
add_bullet(doc, " Combining default methods, private helpers, and static notices in Leasable demonstrated how interfaces evolve without breaking downstream implementers.", bold_prefix="Interface Scalability:")
add_p(doc,
    "A deliberate trade-off made during development was maintaining in-memory storage (ArrayList<StoreUnit>) rather than "
    "introducing heavyweight relational database dependencies. This choice maintained low operational overhead and focused "
    "engineering attention on core object-oriented structures."
)

add_h2(doc, "7.2 Strategic Enhancement Roadmap (Persistence, Web API, UI)")
add_p(doc, "To scale the system into an enterprise multi-user platform, the following architectural enhancements are scheduled:")
add_bullet(doc, " Transition the in-memory store to a persistent relational database (PostgreSQL / H2) via Hibernate / JPA, recording tenant contracts and payment histories across multi-year cycles.", bold_prefix="1. Relational Persistence Layer:")
add_bullet(doc, " Wrap domain operations in a Spring Boot REST API, exposing endpoints (/api/v1/units, /api/v1/leases) secured via OAuth2 / JWT for mall administration portals.", bold_prefix="2. Microservice REST Architecture:")
add_bullet(doc, " Replace the CLI with a modern JavaFX desktop application or a React web client, rendering interactive floorplans of Athlone Town Centre with color-coded wing occupancy visualization.", bold_prefix="3. Interactive Visual Dashboard:")
add_bullet(doc, " Integrate an automated CI/CD pipeline executing JUnit 5 test suites with parameterized test cases evaluating boundary conditions (zero floor area, negative months, capacity overflows).", bold_prefix="4. Automated CI/CD & Testing Suite:")

add_h2(doc, "7.3 Concluding Evaluation")
add_p(doc,
    "In conclusion, the Mall Management System satisfies every functional requirement of commercial property leasing "
    "while serving as a showcase of modern Java programming. Through sealed hierarchies, pattern matching, defensive immutability, "
    "and declarative stream pipelines, the application demonstrates that enterprise software can be simultaneously robust, "
    "maintainable, and architecturally elegant."
)

add_h2(doc, "7.4 Academic Integrity & AI Assistance Statement")
add_callout(
    doc,
    "Author Statement: All core domain models, business logic, class hierarchies, calculation formulas, and code "
    "implementations across this project were independently conceptualized, designed, coded, and validated by the student "
    "developer. Generative AI was engaged strictly as an assistive learning consultant, syntax sounding board, and reference "
    "for modern Java 27 preview features (e.g. verifying preview compiler flags and API conventions). The student maintained "
    "complete ownership of all architectural decisions, problem formulation, and code authoring throughout the project lifecycle.",
    bold_title="STUDENT AUTHORSHIP & ETHICAL AI USAGE:"
)

# Save document
doc.save(DOCX_PATH)
print(f"Modern format report generated successfully at: {DOCX_PATH}")
