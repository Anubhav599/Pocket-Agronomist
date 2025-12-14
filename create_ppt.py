"""
Pocket Agronomist - PowerPoint Presentation Generator
Creates a professional PPT for the project
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor

# Create presentation
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Color scheme
PRIMARY_GREEN = RGBColor(46, 125, 50)
DARK_GREEN = RGBColor(27, 94, 32)
LIGHT_GREEN = RGBColor(129, 199, 132)
WHITE = RGBColor(255, 255, 255)
DARK_TEXT = RGBColor(33, 33, 33)
LIGHT_BG = RGBColor(232, 245, 233)

def add_title_slide(title, subtitle):
    """Add a title slide"""
    slide_layout = prs.slide_layouts[6]  # Blank
    slide = prs.slides.add_slide(slide_layout)
    
    # Background shape
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = PRIMARY_GREEN
    shape.line.fill.background()
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(12.333), Inches(1.5))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(54)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER
    
    # Subtitle
    sub_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.2), Inches(12.333), Inches(1.5))
    tf = sub_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = subtitle
    p.font.size = Pt(24)
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER
    
    return slide

def add_content_slide(title, content_items, is_two_column=False):
    """Add a content slide with bullet points"""
    slide_layout = prs.slide_layouts[6]  # Blank
    slide = prs.slides.add_slide(slide_layout)
    
    # Header bar
    header = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.2)
    )
    header.fill.solid()
    header.fill.fore_color.rgb = PRIMARY_GREEN
    header.line.fill.background()
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12.333), Inches(0.8))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = WHITE
    
    # Content
    if is_two_column:
        # Two columns
        mid = (len(content_items) + 1) // 2
        left_items = content_items[:mid]
        right_items = content_items[mid:]
        
        # Left column
        left_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(6), Inches(5.5))
        tf = left_box.text_frame
        tf.word_wrap = True
        for i, item in enumerate(left_items):
            if i == 0:
                p = tf.paragraphs[0]
            else:
                p = tf.add_paragraph()
            p.text = "* " + item
            p.font.size = Pt(18)
            p.font.color.rgb = DARK_TEXT
            p.space_after = Pt(10)
        
        # Right column
        if right_items:
            right_box = slide.shapes.add_textbox(Inches(6.8), Inches(1.5), Inches(6), Inches(5.5))
            tf = right_box.text_frame
            tf.word_wrap = True
            for i, item in enumerate(right_items):
                if i == 0:
                    p = tf.paragraphs[0]
                else:
                    p = tf.add_paragraph()
                p.text = "* " + item
                p.font.size = Pt(18)
                p.font.color.rgb = DARK_TEXT
                p.space_after = Pt(10)
    else:
        content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(12.333), Inches(5.5))
        tf = content_box.text_frame
        tf.word_wrap = True
        for i, item in enumerate(content_items):
            if i == 0:
                p = tf.paragraphs[0]
            else:
                p = tf.add_paragraph()
            p.text = "* " + item
            p.font.size = Pt(20)
            p.font.color.rgb = DARK_TEXT
            p.space_after = Pt(12)
    
    return slide

def add_table_slide(title, headers, rows):
    """Add a slide with a table"""
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    
    # Header bar
    header = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.2)
    )
    header.fill.solid()
    header.fill.fore_color.rgb = PRIMARY_GREEN
    header.line.fill.background()
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12.333), Inches(0.8))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(36)
    p.font.bold = True
    p.font.color.rgb = WHITE
    
    # Table
    cols = len(headers)
    table_rows = len(rows) + 1
    table = slide.shapes.add_table(table_rows, cols, Inches(0.5), Inches(1.6), Inches(12.333), Inches(5)).table
    
    # Set column widths
    for col in table.columns:
        col.width = Inches(12.333 / cols)
    
    # Header row
    for i, header_text in enumerate(headers):
        cell = table.cell(0, i)
        cell.text = header_text
        cell.fill.solid()
        cell.fill.fore_color.rgb = DARK_GREEN
        p = cell.text_frame.paragraphs[0]
        p.font.bold = True
        p.font.color.rgb = WHITE
        p.font.size = Pt(16)
        p.alignment = PP_ALIGN.CENTER
    
    # Data rows
    for row_idx, row_data in enumerate(rows):
        for col_idx, cell_text in enumerate(row_data):
            cell = table.cell(row_idx + 1, col_idx)
            cell.text = cell_text
            p = cell.text_frame.paragraphs[0]
            p.font.size = Pt(14)
            p.font.color.rgb = DARK_TEXT
            if row_idx % 2 == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = LIGHT_BG
    
    return slide

# ========== SLIDE 1: Title ==========
add_title_slide(
    "Pocket Agronomist",
    "AI-Powered Crop Disease Detection | Edge AI | Offline-First\n\nTeam: GenX Innovators | Lead: Anubhav Jain"
)

# ========== SLIDE 2: Problem Statement ==========
add_content_slide("Problem Statement", [
    "Smallholder farmers lack access to timely expert advice for crop diseases",
    "Internet connectivity is spotty in remote agricultural areas",
    "Cloud-heavy solutions are unreliable without consistent internet",
    "Delay in diagnosing pest attacks or nutrient deficiency can ruin entire season's yield",
    "Language barriers prevent farmers from accessing technical information",
    "No centralized system to track disease outbreaks across regions"
])

# ========== SLIDE 3: Solution Proposed ==========
add_content_slide("Solution Proposed", [
    "Offline-First Mobile App - Works without internet connectivity",
    "Edge AI Inference - Lightweight YOLOv8 Nano model runs directly on phone",
    "Real-time Disease Detection - Scan leaves and get instant results",
    "Severity Grading - Classify infections as Low/Medium/Critical",
    "Actionable Remedies - Dosage recommendations based on severity",
    "Multilingual Support - Results in English, Hindi, and regional languages",
    "Geo-Hotspot Tracking - Map disease outbreaks when connectivity restores"
])

# ========== SLIDE 4: What Makes Us Unique ==========
add_content_slide("What Makes Us Unique", [
    "100% OFFLINE - No cloud dependency, works in zero connectivity areas",
    "SEVERITY-BASED DOSAGE - Not just detection, but treatment intensity guidance",
    "PRIVACY-FIRST - All data processed on-device, no farm data leaves the phone",
    "REGIONAL LANGUAGES - Hindi & vernacular audio for illiterate farmers",
    "DISEASE HEAT MAPS - Crowdsourced outbreak tracking for early warnings",
    "ULTRA-LIGHTWEIGHT - Model under 20MB, runs on budget smartphones",
    "FARMER-CENTRIC UX - Simple point-and-shoot, no technical knowledge needed",
    "OPEN ECOSYSTEM - Integrates with govt schemes & agri-input providers"
], is_two_column=True)

# ========== SLIDE 5: Tech Stack ==========
add_table_slide("Tech Stack", 
    ["Component", "Technology", "Purpose"],
    [
        ["AI Model", "YOLOv8 Nano", "Lightweight detection (<20MB)"],
        ["Model Format", "TensorFlow Lite", "Mobile edge inference"],
        ["Training", "Python + Ultralytics", "Model training & export"],
        ["Dataset", "PlantVillage", "54,000+ disease images"],
        ["Web Demo", "Streamlit", "Interactive testing"],
        ["Database", "SQLite", "Offline geo-tracking"],
        ["Mobile", "TFLite Runtime", "Cross-platform deploy"]
    ]
)

# ========== SLIDE 5: Key Features ==========
add_content_slide("Key Features", [
    "Edge Inference - AI runs locally, no API calls",
    "< 2 Second Detection - Fast inference on mid-range phones",
    "Model Size < 20MB - Minimal storage usage",
    "Severity Classification - Low / Medium / Critical",
    "Treatment Recommendations - Remedies per severity",
    "Bilingual Output - English and Hindi support",
    "GPS Tagging - Track disease locations",
    "Offline Sync - Auto-sync when online"
], is_two_column=True)

# ========== SLIDE 6: Feasibility & Viability ==========
add_content_slide("Feasibility & Viability", [
    "TECHNICAL FEASIBILITY:",
    "  - YOLOv8 Nano achieves 98.6% mAP on plant diseases",
    "  - TensorFlow Lite enables efficient on-device inference",
    "  - PlantVillage dataset provides robust training data",
    "ECONOMIC VIABILITY:",
    "  - Zero recurring cloud costs (offline-first approach)",
    "  - Works on existing mid-range smartphones",
    "  - Scalable to millions of farmers at minimal cost",
    "OPERATIONAL VIABILITY:",
    "  - No internet infrastructure required in the field",
    "  - Simple camera-based interface for non-tech users"
])

# ========== SLIDE 7: Market Scope ==========
add_content_slide("Market Scope", [
    "Target Market: 500+ Million smallholder farmers globally",
    "India alone has 140+ Million farming households",
    "Crop losses due to diseases: $220 Billion annually worldwide",
    "Smartphone penetration in rural India: 45% and growing",
    "Government schemes: eNAM, Kisan Suvidha, Digital Agriculture",
    "Integration potential with agricultural extension services",
    "B2B opportunities: agri-input companies and cooperatives",
    "Export potential: Africa, Southeast Asia, Latin America"
])

# ========== SLIDE 8: Future Development ==========
add_content_slide("Future Development", [
    "Phase 1: Expand to more crops (Rice, Wheat, Cotton)",
    "Phase 2: Add pest detection alongside diseases",
    "Phase 3: Nutrient deficiency analysis via leaf color",
    "Phase 4: Weather-based disease prediction alerts",
    "Phase 5: Community farmer-to-farmer sharing",
    "Phase 6: Drone imagery integration",
    "Phase 7: Marketplace for pesticides/fertilizers",
    "Phase 8: AI-powered crop yield estimation"
], is_two_column=True)

# ========== SLIDE 9: Conclusion ==========
add_content_slide("Conclusion", [
    "Pocket Agronomist addresses a critical gap in agricultural technology",
    "Offline-first approach ensures accessibility in remote areas",
    "Edge AI provides fast, reliable, and private disease detection",
    "Severity-based recommendations prevent under/over-treatment",
    "Multilingual support breaks language barriers for farmers",
    "Geo-tracking enables data-driven agricultural policy making",
    "",
    "TOGETHER, WE CAN REDUCE CROP LOSSES AND IMPROVE FOOD SECURITY"
])

# ========== SLIDE 10: Thank You ==========
add_title_slide(
    "Thank You!",
    "Team: GenX Innovators\nLead: Anubhav Jain\n\nQuestions?"
)

# Save presentation
output_path = r"c:\Users\infinix\Downloads\ML_Project\GenX_Pocket_Agronomist.pptx"
prs.save(output_path)
print(f"SUCCESS! Presentation saved to: {output_path}")
print(f"Total slides: {len(prs.slides)}")
