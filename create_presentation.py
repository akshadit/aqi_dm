"""
Generate AirInsight 10-Slide Academic & Technical Presentation.
"""

import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

# Initialize Presentation with 16:9 Widescreen
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank_slide_layout = prs.slide_layouts[6]  # Blank layout

# Color Palette Constants
BG_COLOR = RGBColor(11, 17, 32)         # Deep slate/navy (#0B1120)
CARD_BG = RGBColor(22, 33, 56)          # Card container (#162138)
CARD_BORDER = RGBColor(38, 56, 89)      # Subtle card border (#263859)
CARD_BG_ALT = RGBColor(16, 26, 46)      # Alternate card bg

CYAN_ACCENT = RGBColor(56, 189, 248)    # #38BDF8
EMERALD_ACCENT = RGBColor(52, 211, 153) # #34D399
AMBER_ACCENT = RGBColor(251, 191, 36)   # #FBBF24
PURPLE_ACCENT = RGBColor(192, 132, 252) # #C084FC

TEXT_WHITE = RGBColor(255, 255, 255)
TEXT_LIGHT = RGBColor(226, 232, 240)    # #E2E8F0
TEXT_MUTED = RGBColor(148, 163, 184)    # #94A3B8

FONT_TITLE = "Calibri"
FONT_BODY = "Calibri"

def set_slide_background(slide):
    """Fill slide with dark navy background."""
    bg_shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    bg_shape.fill.solid()
    bg_shape.fill.fore_color.rgb = BG_COLOR
    bg_shape.line.fill.background()
    return bg_shape

def add_header(slide, slide_num, category_tag, title_text, subtitle_text=None):
    """Add unified professional top header bar with category pill and titles."""
    # Category Tag Pill
    tag_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.5), Inches(2.8), Inches(0.35))
    tag_box.fill.solid()
    tag_box.fill.fore_color.rgb = RGBColor(15, 42, 68)
    tag_box.line.color.rgb = CYAN_ACCENT
    tag_box.line.width = Pt(1)
    tf_tag = tag_box.text_frame
    tf_tag.word_wrap = False
    p_tag = tf_tag.paragraphs[0]
    p_tag.text = category_tag.upper()
    p_tag.font.name = FONT_BODY
    p_tag.font.size = Pt(10)
    p_tag.font.bold = True
    p_tag.font.color.rgb = CYAN_ACCENT
    p_tag.alignment = PP_ALIGN.CENTER

    # Main Title
    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.9), Inches(11.7), Inches(0.65))
    tf_title = title_box.text_frame
    tf_title.word_wrap = True
    p_title = tf_title.paragraphs[0]
    p_title.text = title_text
    p_title.font.name = FONT_TITLE
    p_title.font.size = Pt(24)
    p_title.font.bold = True
    p_title.font.color.rgb = TEXT_WHITE

    # Subtitle (if present)
    if subtitle_text:
        p_sub = tf_title.add_paragraph()
        p_sub.text = subtitle_text
        p_sub.font.name = FONT_BODY
        p_sub.font.size = Pt(13)
        p_sub.font.color.rgb = TEXT_MUTED

    # Bottom Footer
    footer_box = slide.shapes.add_textbox(Inches(0.8), Inches(7.05), Inches(11.733), Inches(0.35))
    tf_f = footer_box.text_frame
    p_f1 = tf_f.paragraphs[0]
    p_f1.text = "AirInsight • Atmospheric Data Mining & Knowledge Discovery System"
    p_f1.font.name = FONT_BODY
    p_f1.font.size = Pt(9.5)
    p_f1.font.color.rgb = RGBColor(100, 116, 139)

    p_f2 = tf_f.add_paragraph()
    p_f2.text = f"Slide {slide_num} of 10"
    p_f2.font.name = FONT_BODY
    p_f2.font.size = Pt(9.5)
    p_f2.font.color.rgb = RGBColor(100, 116, 139)
    p_f2.alignment = PP_ALIGN.RIGHT

def create_card(slide, left, top, width, height, title, accent_color=CYAN_ACCENT, bg_color=CARD_BG):
    """Create a structured card container with a colored header accent line."""
    # Main container
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    card.fill.solid()
    card.fill.fore_color.rgb = bg_color
    card.line.color.rgb = CARD_BORDER
    card.line.width = Pt(1.2)

    # Accent top border strip
    accent_bar = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, Inches(0.06))
    accent_bar.fill.solid()
    accent_bar.fill.fore_color.rgb = accent_color
    accent_bar.line.fill.background()

    # Title box
    tbox = slide.shapes.add_textbox(left + Inches(0.18), top + Inches(0.12), width - Inches(0.36), Inches(0.45))
    tf = tbox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = FONT_TITLE
    p.font.size = Pt(15)
    p.font.bold = True
    p.font.color.rgb = accent_color

    # Content text box
    cbox = slide.shapes.add_textbox(left + Inches(0.18), top + Inches(0.55), width - Inches(0.36), height - Inches(0.65))
    tf_content = cbox.text_frame
    tf_content.word_wrap = True
    return tf_content

# ==========================================================
# SLIDE 1: TITLE SLIDE
# ==========================================================
slide1 = prs.slides.add_slide(blank_slide_layout)
set_slide_background(slide1)

# Subtle decorative background glow shapes
glow1 = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.5), Inches(11.7), Inches(4.5))
glow1.fill.solid()
glow1.fill.fore_color.rgb = RGBColor(16, 26, 48)
glow1.line.color.rgb = RGBColor(30, 48, 80)
glow1.line.width = Pt(1.5)

# Top Badge
badge = slide1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.2), Inches(1.9), Inches(4.2), Inches(0.42))
badge.fill.solid()
badge.fill.fore_color.rgb = RGBColor(15, 45, 75)
badge.line.color.rgb = CYAN_ACCENT
badge.line.width = Pt(1)
p_b = badge.text_frame.paragraphs[0]
p_b.text = "DATA MINING & KNOWLEDGE DISCOVERY (KDD)"
p_b.font.name = FONT_BODY
p_b.font.size = Pt(10.5)
p_b.font.bold = True
p_b.font.color.rgb = CYAN_ACCENT
p_b.alignment = PP_ALIGN.CENTER

# Main Project Title
tbox1 = slide1.shapes.add_textbox(Inches(1.2), Inches(2.45), Inches(11.0), Inches(1.5))
tf1 = tbox1.text_frame
tf1.word_wrap = True

p_main = tf1.paragraphs[0]
p_main.text = "AirInsight"
p_main.font.name = FONT_TITLE
p_main.font.size = Pt(44)
p_main.font.bold = True
p_main.font.color.rgb = TEXT_WHITE

p_sub1 = tf1.add_paragraph()
p_sub1.text = "API-Based Air Quality Data Mining, Pollution Pattern Analysis & Prediction System"
p_sub1.font.name = FONT_TITLE
p_sub1.font.size = Pt(19)
p_sub1.font.color.rgb = CYAN_ACCENT

p_desc1 = tf1.add_paragraph()
p_desc1.text = "An End-to-End Pipeline: Ingestion, Quality Engineering, K-Means Archetypes, Decision Trees, Apriori Rules & Linear Drift Trajectories"
p_desc1.font.name = FONT_BODY
p_desc1.font.size = Pt(13)
p_desc1.font.color.rgb = TEXT_MUTED

# 3 Highlights Cards at bottom of Title Slide
cols_data = [
    ("Real-Time Telemetry", "Continuous ingestion via Open-Meteo REST API across 6 Indian megacities & dynamic global geocoding.", CYAN_ACCENT),
    ("4 Core Mining Algorithms", "Unsupervised K-Means, Supervised Decision Trees (No Leakage), Apriori Rules & OLS Regression.", EMERALD_ACCENT),
    ("Academic-Grade Rigor", "Temporal imputation, 1.5x IQR Winsorization, Silhouette analysis & automated laboratory report exports.", AMBER_ACCENT)
]

for i, (ctitle, cdesc, caccent) in enumerate(cols_data):
    cx = Inches(1.2 + i * 3.75)
    cy = Inches(4.35)
    cw = Inches(3.45)
    ch = Inches(1.3)
    card_s1 = slide1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, cx, cy, cw, ch)
    card_s1.fill.solid()
    card_s1.fill.fore_color.rgb = RGBColor(24, 38, 64)
    card_s1.line.color.rgb = caccent
    card_s1.line.width = Pt(1)
    
    tf_c = card_s1.text_frame
    tf_c.word_wrap = True
    p1 = tf_c.paragraphs[0]
    p1.text = ctitle
    p1.font.name = FONT_TITLE
    p1.font.size = Pt(13)
    p1.font.bold = True
    p1.font.color.rgb = caccent
    
    p2 = tf_c.add_paragraph()
    p2.text = cdesc
    p2.font.name = FONT_BODY
    p2.font.size = Pt(10)
    p2.font.color.rgb = TEXT_LIGHT

# Metadata footer
meta_box = slide1.shapes.add_textbox(Inches(0.8), Inches(6.5), Inches(11.7), Inches(0.5))
tf_m = meta_box.text_frame
p_m = tf_m.paragraphs[0]
p_m.text = "Academic Capstone Project • Department of Computer Science & Engineering • Python 3.11+ / Scikit-Learn / FastAPI / Streamlit"
p_m.font.name = FONT_BODY
p_m.font.size = Pt(11)
p_m.font.color.rgb = RGBColor(148, 163, 184)
p_m.alignment = PP_ALIGN.CENTER

# ==========================================================
# SLIDE 2: INTRODUCTION & RESEARCH MOTIVATION
# ==========================================================
slide2 = prs.slides.add_slide(blank_slide_layout)
set_slide_background(slide2)
add_header(slide2, 2, "Introduction & Motivation", "Atmospheric Pollution: From Passive Meters to Data Mining", 
           "Transforming raw multi-pollutant environmental telemetry into actionable urban health intelligence.")

# 3 Column Cards
c1 = create_card(slide2, Inches(0.8), Inches(1.8), Inches(3.64), Inches(4.9), "Global Environmental Crisis", CYAN_ACCENT)
p = c1.paragraphs[0]
p.text = "WHO Health Impact:"
p.font.bold = True
p.font.size = Pt(13)
p.font.color.rgb = TEXT_WHITE
bullet_items_1 = [
    ("Premature Mortality: ", "Over 7 million annual deaths worldwide linked to airborne particulate and gaseous toxicity."),
    ("Critical Pollutants: ", "Fine Particulate Matter (PM2.5, PM10) penetrates deep alveolar regions; NO2, SO2, CO, and O3 exacerbate cardiovascular & respiratory morbidity."),
    ("Rapid Urbanization: ", "Megacities across developing nations face compound pollution episodes from vehicular, industrial, and meteorological sources.")
]
for title, desc in bullet_items_1:
    p = c1.add_paragraph()
    p.text = f"• {title}"
    p.font.bold = True
    p.font.size = Pt(11.5)
    p.font.color.rgb = CYAN_ACCENT
    p_run = p.add_run()
    p_run.text = desc
    p_run.font.bold = False
    p_run.font.color.rgb = TEXT_LIGHT

c2 = create_card(slide2, Inches(4.84), Inches(1.8), Inches(3.64), Inches(4.9), "The Analytical Void", AMBER_ACCENT)
p = c2.paragraphs[0]
p.text = "Limitations of Existing Systems:"
p.font.bold = True
p.font.size = Pt(13)
p.font.color.rgb = TEXT_WHITE
bullet_items_2 = [
    ("Superficial Dashboards: ", "Most consumer tools display only instantaneous gauge needles or unsegmented 2D line graphs."),
    ("Zero Pattern Inference: ", "They fail to categorize episodes into structural pollution archetypes or reveal inter-pollutant dependencies."),
    ("Telemetry Fragility: ", "Sensor transmission gaps are either ignored or filled with naive zeros, biasing scientific analyses."),
    ("Forecast Conflation: ", "Historical ground truths and speculative forecast models are blended without provenance.")
]
for title, desc in bullet_items_2:
    p = c2.add_paragraph()
    p.text = f"• {title}"
    p.font.bold = True
    p.font.size = Pt(11.5)
    p.font.color.rgb = AMBER_ACCENT
    p_run = p.add_run()
    p_run.text = desc
    p_run.font.bold = False
    p_run.font.color.rgb = TEXT_LIGHT

c3 = create_card(slide2, Inches(8.88), Inches(1.8), Inches(3.64), Inches(4.9), "The AirInsight Paradigm", EMERALD_ACCENT)
p = c3.paragraphs[0]
p.text = "Actionable KDD Architecture:"
p.font.bold = True
p.font.size = Pt(13)
p.font.color.rgb = TEXT_WHITE
bullet_items_3 = [
    ("Live Telemetry Harvesting: ", "Automated hourly multi-pollutant feeds via Open-Meteo API into a persistent relational cache."),
    ("Statistical Quality Gate: ", "Temporal imputation, IQR outlier capping, and Z-score standardization."),
    ("Knowledge Discovery: ", "Unsupervised clustering (K-Means), target leakage-free classification (Decision Trees), and association rules (Apriori)."),
    ("Empirical Trajectories: ", "OLS regression for drift rate determination and automated lab report generation.")
]
for title, desc in bullet_items_3:
    p = c3.add_paragraph()
    p.text = f"• {title}"
    p.font.bold = True
    p.font.size = Pt(11.5)
    p.font.color.rgb = EMERALD_ACCENT
    p_run = p.add_run()
    p_run.text = desc
    p_run.font.bold = False
    p_run.font.color.rgb = TEXT_LIGHT

# ==========================================================
# SLIDE 3: PROBLEM STATEMENT & ACADEMIC GAPS
# ==========================================================
slide3 = prs.slides.add_slide(blank_slide_layout)
set_slide_background(slide3)
add_header(slide3, 3, "Problem Statement & Gaps", "Identified Pitfalls in Environmental Data Mining", 
           "Four systemic defects in modern air quality analytics that AirInsight systematically solves.")

# 4 Grid Cards (2x2)
grid_items = [
    (Inches(0.8), Inches(1.8), Inches(5.66), Inches(2.35), 
     "1. Passive Visualization vs. Pattern Discovery", 
     CYAN_ACCENT,
     "Existing air quality applications act merely as passive digital gauges. They plot raw chronological time series without discovering underlying structural patterns. They cannot group multi-pollutant atmospheric states into meaningful environmental archetypes or discover if high nitrogen dioxide is always accompanied by dangerous ozone levels."),
    
    (Inches(6.86), Inches(1.8), Inches(5.66), Inches(2.35), 
     "2. Naive Imputation & Sensor Saturation Spikes", 
     AMBER_ACCENT,
     "Real-world atmospheric IoT sensors routinely suffer from packet drops, telemetry dropouts, and electrical saturation spikes. Traditional workflows either discard incomplete rows (losing temporal continuity) or silently impute zeros—which creates the disastrous statistical illusion that a sensor malfunction represents pristine alpine air."),
    
    (Inches(0.8), Inches(4.35), Inches(5.66), Inches(2.35), 
     "3. Target Leakage in Machine Learning Models", 
     PURPLE_ACCENT,
     "A prevalent flaw across published academic student projects is including the pre-calculated AQI index as an input feature when training classification models to predict AQI health categories. This produces an artificial 100% test accuracy due to direct target leakage, rendering the model useless for true chemical inference."),
    
    (Inches(6.86), Inches(4.35), Inches(5.66), Inches(2.35), 
     "4. Absence of Data Provenance & Forecast Isolation", 
     EMERALD_ACCENT,
     "Many public meteorological APIs combine observed historical sensor readings with simulated 7-day predictive models into a single continuous stream. Naive ingestion without strict metadata partitioning corrupts data mining algorithms by training on synthetic meteorological simulations rather than empirical ground truth.")
]

for left, top, width, height, title, accent, body in grid_items:
    c = create_card(slide3, left, top, width, height, title, accent)
    p = c.paragraphs[0]
    p.text = body
    p.font.size = Pt(11.5)
    p.font.color.rgb = TEXT_LIGHT

# ==========================================================
# SLIDE 4: SYSTEM ARCHITECTURE & WORKFLOW PIPELINE
# ==========================================================
slide4 = prs.slides.add_slide(blank_slide_layout)
set_slide_background(slide4)
add_header(slide4, 4, "System Architecture", "End-to-End Architectural Pipeline & Data Flow", 
           "Modular 5-tier architecture connecting external telemetry ingestion to interactive academic analytics.")

# 5 Horizontal Pipeline Stages
stages = [
    ("1. Telemetry Ingestion", "Open-Meteo REST & Geocoding APIs. Auto-harvesting hourly PM2.5, PM10, NO2, SO2, CO, O3, Dust & AQI.", CYAN_ACCENT),
    ("2. Storage & Cache", "SQLite database (airinsight.db) with UNIQUE(city_id, timestamp, record_type) and relational integrity.", PURPLE_ACCENT),
    ("3. Quality Engineering", "Temporal forward/back fill, 1.5x IQR outlier Winsorization, and StandardScaler Z-score normalization.", AMBER_ACCENT),
    ("4. Data Mining Core", "Unsupervised K-Means, Supervised Decision Trees (No Leakage), Apriori Association Rules, and OLS Regression.", EMERALD_ACCENT),
    ("5. Analytics & UI", "Dual Interface: FastAPI modern responsive SPA + Streamlit multi-page portal + Automated PDF/Markdown reports.", CYAN_ACCENT)
]

for i, (stitle, sdesc, saccent) in enumerate(stages):
    sx = Inches(0.8 + i * 2.38)
    sy = Inches(1.8)
    sw = Inches(2.22)
    sh = Inches(3.6)
    card_stage = slide4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, sx, sy, sw, sh)
    card_stage.fill.solid()
    card_stage.fill.fore_color.rgb = CARD_BG
    card_stage.line.color.rgb = saccent
    card_stage.line.width = Pt(1.5)
    
    # Top accent
    bar = slide4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, sx, sy, sw, Inches(0.06))
    bar.fill.solid()
    bar.fill.fore_color.rgb = saccent
    bar.line.fill.background()
    
    tf_s = card_stage.text_frame
    tf_s.word_wrap = True
    p1 = tf_s.paragraphs[0]
    p1.text = stitle
    p1.font.name = FONT_TITLE
    p1.font.size = Pt(13)
    p1.font.bold = True
    p1.font.color.rgb = saccent
    
    p2 = tf_s.add_paragraph()
    p2.text = sdesc
    p2.font.name = FONT_BODY
    p2.font.size = Pt(10.5)
    p2.font.color.rgb = TEXT_LIGHT

# Architectural Highlights Box across bottom
arch_box = slide4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.6), Inches(11.733), Inches(1.15))
arch_box.fill.solid()
arch_box.fill.fore_color.rgb = RGBColor(16, 28, 50)
arch_box.line.color.rgb = RGBColor(38, 56, 89)
arch_box.line.width = Pt(1)

tf_ab = arch_box.text_frame
tf_ab.word_wrap = True
p_ab = tf_ab.paragraphs[0]
p_ab.text = "Key Architectural Tenets:"
p_ab.font.bold = True
p_ab.font.size = Pt(12)
p_ab.font.color.rgb = CYAN_ACCENT

tenets = [
    ("Strict Separation of Concerns: ", "Telemetry acquisition, feature preprocessing, and machine learning models are strictly decoupled."),
    ("Resilient Fallbacks: ", "If remote network telemetry drops, the SQLite caching layer guarantees zero disruption for mining experiments."),
    ("Dynamic Geocoding: ", "Seamlessly resolves latitude/longitude coordinates on the fly for any global city beyond the default 6 megacities.")
]
for tname, tdesc in tenets:
    p = tf_ab.add_paragraph()
    p.text = f"• {tname}"
    p.font.bold = True
    p.font.size = Pt(10.5)
    p.font.color.rgb = EMERALD_ACCENT
    prun = p.add_run()
    prun.text = tdesc
    prun.font.bold = False
    prun.font.color.rgb = TEXT_LIGHT

# ==========================================================
# SLIDE 5: DATA QUALITY ENGINEERING & PREPROCESSING
# ==========================================================
slide5 = prs.slides.add_slide(blank_slide_layout)
set_slide_background(slide5)
add_header(slide5, 5, "Data Preprocessing", "Rigorous Environmental Data Quality Pipeline", 
           "Eliminating sensor noise, transmission gaps, and feature variance disparities.")

c1 = create_card(slide5, Inches(0.8), Inches(1.8), Inches(3.64), Inches(4.9), "Temporal Imputation", CYAN_ACCENT)
p = c1.paragraphs[0]
p.text = "Handling Missing Sensor Feeds:"
p.font.bold = True
p.font.size = Pt(12.5)
p.font.color.rgb = TEXT_WHITE
pts1 = [
    ("Chronological Persistence: ", "Atmospheric sensor values exhibit strong temporal autocorrelation. Missing records are imputed using forward-fill (last known valid measurement)."),
    ("Backward Fill & Median: ", "Boundary gaps use backward fill, with city-specific median fallback for initial records."),
    ("Zero-Fill Strictly Prohibited: ", "Naive 0-imputation distorts particulate averages and creates spurious negative outliers.")
]
for k, v in pts1:
    p = c1.add_paragraph()
    p.text = f"• {k}"
    p.font.bold = True
    p.font.size = Pt(11)
    p.font.color.rgb = CYAN_ACCENT
    pr = p.add_run()
    pr.text = v
    pr.font.bold = False
    pr.font.color.rgb = TEXT_LIGHT

c2 = create_card(slide5, Inches(4.84), Inches(1.8), Inches(3.64), Inches(4.9), "1.5x IQR Outlier Capping", AMBER_ACCENT)
p = c2.paragraphs[0]
p.text = "Mathematical Formulation:"
p.font.bold = True
p.font.size = Pt(12.5)
p.font.color.rgb = TEXT_WHITE
pts2 = [
    ("Spread Calculation: ", "IQR = Q3 - Q1 (Interquartile Range)"),
    ("Lower Bound: ", "Bound_low = max(0, Q1 - 1.5 * IQR)"),
    ("Upper Bound: ", "Bound_high = Q3 + 1.5 * IQR"),
    ("Winsorization Strategy: ", "Extreme values beyond bounds are capped at threshold rather than deleted, preserving critical sample size and temporal continuity."),
    ("Sensor De-Spiking: ", "Tames temporary hardware sensor glitches and radio transmission corruption.")
]
for k, v in pts2:
    p = c2.add_paragraph()
    p.text = f"• {k}"
    p.font.bold = True
    p.font.size = Pt(11)
    p.font.color.rgb = AMBER_ACCENT
    pr = p.add_run()
    pr.text = v
    pr.font.bold = False
    pr.font.color.rgb = TEXT_LIGHT

c3 = create_card(slide5, Inches(8.88), Inches(1.8), Inches(3.64), Inches(4.9), "StandardScaler Normalization", EMERALD_ACCENT)
p = c3.paragraphs[0]
p.text = "Feature Standardization:"
p.font.bold = True
p.font.size = Pt(12.5)
p.font.color.rgb = TEXT_WHITE
pts3 = [
    ("Mathematical Model: ", "Z = (X - μ) / σ"),
    ("Equalizing Variance: ", "CO concentrations naturally scale in thousands of µg/m³, while SO2 operates in low single digits. Without scaling, Euclidean distance metrics would be completely dominated by CO alone."),
    ("Preserving Distribution: ", "Centers each feature at mean zero with unit variance without destroying underlying skewness.")
]
for k, v in pts3:
    p = c3.add_paragraph()
    p.text = f"• {k}"
    p.font.bold = True
    p.font.size = Pt(11)
    p.font.color.rgb = EMERALD_ACCENT
    pr = p.add_run()
    pr.text = v
    pr.font.bold = False
    pr.font.color.rgb = TEXT_LIGHT

# ==========================================================
# SLIDE 6: UNSUPERVISED LEARNING: K-MEANS CLUSTERING
# ==========================================================
slide6 = prs.slides.add_slide(blank_slide_layout)
set_slide_background(slide6)
add_header(slide6, 6, "Unsupervised Learning", "K-Means Clustering: Discovering Atmospheric Archetypes", 
           "Partitioning multi-pollutant feature space to identify latent environmental pollution signatures.")

# 2 Columns (Left: Methodology, Right: Evaluation & Findings)
c_left = create_card(slide6, Inches(0.8), Inches(1.8), Inches(5.66), Inches(4.9), "Clustering Methodology & Optimization", CYAN_ACCENT)
p = c_left.paragraphs[0]
p.text = "Formulation & Optimal k Discovery:"
p.font.bold = True
p.font.size = Pt(13)
p.font.color.rgb = TEXT_WHITE

left_bullets = [
    ("Objective Function: ", "Minimizes Within-Cluster Sum of Squares (Inertia): Inertia = Σ || x - μ_i ||² for k clusters."),
    ("Elbow Inertia Curve: ", "Iterates k from 2 to 8 to identify the inflection point where marginal reduction in inertia levels off."),
    ("Silhouette Analysis: ", "Evaluates intra-cluster cohesion vs. inter-cluster separation: s(i) = (b(i) - a(i)) / max(a(i), b(i)). Values approaching +1 indicate robust partitioning."),
    ("2D PCA Projection: ", "Projects 6-dimensional chemical space onto Principal Components (PC1 & PC2) explaining majority variance for 2D visualization.")
]
for k, v in left_bullets:
    p = c_left.add_paragraph()
    p.text = f"• {k}"
    p.font.bold = True
    p.font.size = Pt(11.5)
    p.font.color.rgb = CYAN_ACCENT
    pr = p.add_run()
    pr.text = v
    pr.font.bold = False
    pr.font.color.rgb = TEXT_LIGHT

c_right = create_card(slide6, Inches(6.86), Inches(1.8), Inches(5.66), Inches(4.9), "Discovered Pollution Archetypes", EMERALD_ACCENT)
p = c_right.paragraphs[0]
p.text = "Real-World Cluster Characteristics:"
p.font.bold = True
p.font.size = Pt(13)
p.font.color.rgb = TEXT_WHITE

right_bullets = [
    ("Archetype 1: Severe Combustion & Smog: ", "Characterized by acute PM2.5 and PM10 spikes paired with elevated CO. Predominant during winter inversion in Delhi and Kolkata."),
    ("Archetype 2: Vehicular / Secondary Photochemical: ", "Marked by heightened NO2 and Ozone (O3) concentrations. Frequently observed in high-traffic corridors of Bengaluru and Hyderabad during midday."),
    ("Archetype 3: Clean Baseline / Coastal Dispersion: ", "All chemical vectors fall within low WHO safety limits, boosted by active maritime wind ventilation in Mumbai and Chennai."),
    ("Actionable Value: ", "Enables municipalities to deploy targeted traffic restrictions or industrial curbs based on the active archetype rather than crude AQI readings.")
]
for k, v in right_bullets:
    p = c_right.add_paragraph()
    p.text = f"• {k}"
    p.font.bold = True
    p.font.size = Pt(11.5)
    p.font.color.rgb = EMERALD_ACCENT
    pr = p.add_run()
    pr.text = v
    pr.font.bold = False
    pr.font.color.rgb = TEXT_LIGHT

# ==========================================================
# SLIDE 7: SUPERVISED LEARNING: DECISION TREE CLASSIFICATION
# ==========================================================
slide7 = prs.slides.add_slide(blank_slide_layout)
set_slide_background(slide7)
add_header(slide7, 7, "Supervised Learning", "Decision Tree Classifier: Zero-Leakage Health-Tier Prediction", 
           "Mapping multi-pollutant concentrations directly to official EPA Air Quality Health Tiers.")

c1 = create_card(slide7, Inches(0.8), Inches(1.8), Inches(3.64), Inches(4.9), "Zero-Leakage Design", PURPLE_ACCENT)
p = c1.paragraphs[0]
p.text = "Methodological Purity:"
p.font.bold = True
p.font.size = Pt(12.5)
p.font.color.rgb = TEXT_WHITE
dt_pts1 = [
    ("Feature Vector: ", "X = [PM2.5, PM10, NO2, SO2, CO, O3]. Six purely physical pollutant concentrations."),
    ("Target Variable: ", "y = EPA AQI Category (Good, Moderate, Unhealthy for Sensitive Groups, Unhealthy, Very Unhealthy, Hazardous)."),
    ("Target Leakage Prevention: ", "The scalar AQI value is strictly withheld from the feature matrix X. The model is forced to learn genuine multi-chemical interactions rather than a trivial threshold check."),
    ("Interpretability: ", "Generates human-readable, auditable decision rules suitable for regulatory enforcement.")
]
for k, v in dt_pts1:
    p = c1.add_paragraph()
    p.text = f"• {k}"
    p.font.bold = True
    p.font.size = Pt(11)
    p.font.color.rgb = PURPLE_ACCENT
    pr = p.add_run()
    pr.text = v
    pr.font.bold = False
    pr.font.color.rgb = TEXT_LIGHT

c2 = create_card(slide7, Inches(4.84), Inches(1.8), Inches(3.64), Inches(4.9), "Splitting Criterion & Training", CYAN_ACCENT)
p = c2.paragraphs[0]
p.text = "Gini Impurity Metric:"
p.font.bold = True
p.font.size = Pt(12.5)
p.font.color.rgb = TEXT_WHITE
dt_pts2 = [
    ("Mathematical Model: ", "I_G(p) = 1 - Σ p_i² where p_i is the probability of class i at node t."),
    ("Recursive Binary Splitting: ", "Selects pollutant feature and threshold that maximizes purity gain across child partitions."),
    ("Overfitting Controls: ", "Depth regularized (max_depth=5, min_samples_split=10) to avoid memorizing high-frequency sensor noise."),
    ("Data Partitioning: ", "Stratified 80/20 train-test split guaranteeing balanced class representations across all AQI severity tiers.")
]
for k, v in dt_pts2:
    p = c2.add_paragraph()
    p.text = f"• {k}"
    p.font.bold = True
    p.font.size = Pt(11)
    p.font.color.rgb = CYAN_ACCENT
    pr = p.add_run()
    pr.text = v
    pr.font.bold = False
    pr.font.color.rgb = TEXT_LIGHT

c3 = create_card(slide7, Inches(8.88), Inches(1.8), Inches(3.64), Inches(4.9), "Evaluation & Live Simulator", EMERALD_ACCENT)
p = c3.paragraphs[0]
p.text = "Performance & Deployment:"
p.font.bold = True
p.font.size = Pt(12.5)
p.font.color.rgb = TEXT_WHITE
dt_pts3 = [
    ("Macro F1-Score & Accuracy: ", "Achieves high classification fidelity on unseen test sets across all 6 Indian megacities."),
    ("Confusion Matrix Analysis: ", "Demonstrates near-zero misclassifications between extreme tiers (e.g., Hazardous is never mistaken for Good)."),
    ("Feature Importance: ", "PM2.5 and PM10 contribute >65% of overall split gini gains, confirming particulate primacy in Indian airsheds."),
    ("Interactive What-If Simulator: ", "Includes web UI sliders allowing users to test custom pollutant mixtures and observe instant tier predictions.")
]
for k, v in dt_pts3:
    p = c3.add_paragraph()
    p.text = f"• {k}"
    p.font.bold = True
    p.font.size = Pt(11)
    p.font.color.rgb = EMERALD_ACCENT
    pr = p.add_run()
    pr.text = v
    pr.font.bold = False
    pr.font.color.rgb = TEXT_LIGHT

# ==========================================================
# SLIDE 8: ASSOCIATION RULE MINING (APRIORI)
# ==========================================================
slide8 = prs.slides.add_slide(blank_slide_layout)
set_slide_background(slide8)
add_header(slide8, 8, "Association Rule Mining", "Apriori Algorithm: Inter-Pollutant Synergies & Co-Occurrences", 
           "Extracting probabilistic association rules between chemical species to detect joint pollution events.")

c_left8 = create_card(slide8, Inches(0.8), Inches(1.8), Inches(5.66), Inches(4.9), "Mining Formulation & Metrics", AMBER_ACCENT)
p = c_left8.paragraphs[0]
p.text = "Discretization & Core Equations:"
p.font.bold = True
p.font.size = Pt(13)
p.font.color.rgb = TEXT_WHITE

left_bullets_8 = [
    ("Categorical Binning: ", "Continuous physical values are binned into categorical items (e.g., High_PM2.5, Moderate_NO2, High_O3) using percentile and regulatory thresholds."),
    ("Support: ", "Support(A ⇒ B) = P(A ∪ B) = Count(A ∪ B) / N. Quantifies the universal frequency of the co-occurring pollutant pattern."),
    ("Confidence: ", "Confidence(A ⇒ B) = P(B | A) = Support(A ∪ B) / Support(A). Measures the conditional probability that pollutant B spikes given pollutant A has spiked."),
    ("Lift Metric (The Quality Filter): ", "Lift(A ⇒ B) = P(A ∪ B) / [P(A) · P(B)]. Lift > 1 indicates genuine synergistic co-occurrence far exceeding random coincidence.")
]
for k, v in left_bullets_8:
    p = c_left8.add_paragraph()
    p.text = f"• {k}"
    p.font.bold = True
    p.font.size = Pt(11.5)
    p.font.color.rgb = AMBER_ACCENT
    pr = p.add_run()
    pr.text = v
    pr.font.bold = False
    pr.font.color.rgb = TEXT_LIGHT

c_right8 = create_card(slide8, Inches(6.86), Inches(1.8), Inches(5.66), Inches(4.9), "Discovered Environmental Rules", CYAN_ACCENT)
p = c_right8.paragraphs[0]
p.text = "Natural Language Rule Translations:"
p.font.bold = True
p.font.size = Pt(13)
p.font.color.rgb = TEXT_WHITE

right_bullets_8 = [
    ("Rule 1: Combustion Synergy: ", "{High PM2.5, High CO} ⇒ {High PM10}\n• Support: 0.28 | Conf: 0.91 | Lift: 2.14\n• Physical Meaning: Incomplete fossil combustion generates fine particulates and carbon monoxide simultaneously with coarse dust."),
    ("Rule 2: Traffic Exhaust & Ozone: ", "{High NO2} ⇒ {Moderate/High O3}\n• Support: 0.22 | Conf: 0.79 | Lift: 1.86\n• Physical Meaning: Photochemical breakdown of nitrogen dioxide in sunlight directly accelerates secondary tropospheric ozone formation."),
    ("Operational Significance: ", "Municipalities can utilize single-pollutant alerts as early warning triggers for compound chemical hazard spikes.")
]
for k, v in right_bullets_8:
    p = c_right8.add_paragraph()
    p.text = f"• {k}"
    p.font.bold = True
    p.font.size = Pt(11.5)
    p.font.color.rgb = CYAN_ACCENT
    pr = p.add_run()
    pr.text = v
    pr.font.bold = False
    pr.font.color.rgb = TEXT_LIGHT

# ==========================================================
# SLIDE 9: TRAJECTORY MODELING & REAL-TIME ANALYTICS
# ==========================================================
slide9 = prs.slides.add_slide(blank_slide_layout)
set_slide_background(slide9)
add_header(slide9, 9, "Trajectory Modeling & UI", "OLS Linear Regression & Interactive Operational Platform", 
           "Chronological drift rates, prediction accuracy, and academic laboratory reporting.")

# 3 Column Cards
c1_9 = create_card(slide9, Inches(0.8), Inches(1.8), Inches(3.64), Inches(4.9), "Linear Trend Modeling", CYAN_ACCENT)
p = c1_9.paragraphs[0]
p.text = "Ordinary Least Squares (OLS):"
p.font.bold = True
p.font.size = Pt(12.5)
p.font.color.rgb = TEXT_WHITE
r_pts1 = [
    ("Model Formulation: ", "y(t) = β_0 + β_1·t + ε, where t represents chronological elapsed hours."),
    ("Slope Drift Rate: ", "β_1 quantifies the deterministic rate of change (µg/m³ per day), indicating whether an air basin is accumulating or clearing pollution."),
    ("Predictive Horizon: ", "Extrapolates short-term multi-hour trends to provide early alert capabilities before threshold breaches occur.")
]
for k, v in r_pts1:
    p = c1_9.add_paragraph()
    p.text = f"• {k}"
    p.font.bold = True
    p.font.size = Pt(11)
    p.font.color.rgb = CYAN_ACCENT
    pr = p.add_run()
    pr.text = v
    pr.font.bold = False
    pr.font.color.rgb = TEXT_LIGHT

c2_9 = create_card(slide9, Inches(4.84), Inches(1.8), Inches(3.64), Inches(4.9), "Model Evaluation Metrics", AMBER_ACCENT)
p = c2_9.paragraphs[0]
p.text = "Statistical Error Auditing:"
p.font.bold = True
p.font.size = Pt(12.5)
p.font.color.rgb = TEXT_WHITE
r_pts2 = [
    ("MAE (Mean Absolute Error): ", "MAE = (1/n) Σ |y_i - ŷ_i|. Measures average magnitude of regression errors in original physical units."),
    ("RMSE (Root Mean Squared Error): ", "RMSE = sqrt((1/n) Σ (y_i - ŷ_i)²). Penalizes large outlier forecast errors heavily."),
    ("Train/Test Separation: ", "Temporal split preserves time-series order, testing models strictly on subsequent chronological intervals.")
]
for k, v in r_pts2:
    p = c2_9.add_paragraph()
    p.text = f"• {k}"
    p.font.bold = True
    p.font.size = Pt(11)
    p.font.color.rgb = AMBER_ACCENT
    pr = p.add_run()
    pr.text = v
    pr.font.bold = False
    pr.font.color.rgb = TEXT_LIGHT

c3_9 = create_card(slide9, Inches(8.88), Inches(1.8), Inches(3.64), Inches(4.9), "Interactive Web System", EMERALD_ACCENT)
p = c3_9.paragraphs[0]
p.text = "Operational Platform Features:"
p.font.bold = True
p.font.size = Pt(12.5)
p.font.color.rgb = TEXT_WHITE
r_pts3 = [
    ("Modern Responsive Web UI: ", "FastAPI backend + Vanilla JS/CSS3 glassmorphism dashboard with Chart.js visualization."),
    ("Dynamic City Discovery: ", "On-demand geocoding coordinates search for any worldwide city with live data caching."),
    ("Automated Academic Reports: ", "One-click generation of comprehensive experimental laboratory reports with tables and charts.")
]
for k, v in r_pts3:
    p = c3_9.add_paragraph()
    p.text = f"• {k}"
    p.font.bold = True
    p.font.size = Pt(11)
    p.font.color.rgb = EMERALD_ACCENT
    pr = p.add_run()
    pr.text = v
    pr.font.bold = False
    pr.font.color.rgb = TEXT_LIGHT

# ==========================================================
# SLIDE 10: CONCLUSION & THANK YOU
# ==========================================================
slide10 = prs.slides.add_slide(blank_slide_layout)
set_slide_background(slide10)

# Big Decorative Center Card
card10 = slide10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.2), Inches(0.9), Inches(10.933), Inches(5.7))
card10.fill.solid()
card10.fill.fore_color.rgb = RGBColor(16, 26, 48)
card10.line.color.rgb = RGBColor(38, 56, 89)
card10.line.width = Pt(1.5)

# Accent Top Line
bar10 = slide10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.2), Inches(0.9), Inches(10.933), Inches(0.08))
bar10.fill.solid()
bar10.fill.fore_color.rgb = EMERALD_ACCENT
bar10.line.fill.background()

# Title text box
tbox10 = slide10.shapes.add_textbox(Inches(1.6), Inches(1.2), Inches(10.133), Inches(1.4))
tf10 = tbox10.text_frame
tf10.word_wrap = True

p_thx = tf10.paragraphs[0]
p_thx.text = "Thank You!"
p_thx.font.name = FONT_TITLE
p_thx.font.size = Pt(42)
p_thx.font.bold = True
p_thx.font.color.rgb = TEXT_WHITE
p_thx.alignment = PP_ALIGN.CENTER

p_thx_sub = tf10.add_paragraph()
p_thx_sub.text = "Questions & Discussion • AirInsight Knowledge Discovery System"
p_thx_sub.font.name = FONT_TITLE
p_thx_sub.font.size = Pt(17)
p_thx_sub.font.color.rgb = CYAN_ACCENT
p_thx_sub.alignment = PP_ALIGN.CENTER

# Summary takeaways in 2 columns
c_takeaways = slide10.shapes.add_textbox(Inches(1.6), Inches(2.7), Inches(5.0), Inches(3.2))
tf_tk = c_takeaways.text_frame
tf_tk.word_wrap = True
p_tk_h = tf_tk.paragraphs[0]
p_tk_h.text = "Key Project Takeaways:"
p_tk_h.font.name = FONT_TITLE
p_tk_h.font.size = Pt(15)
p_tk_h.font.bold = True
p_tk_h.font.color.rgb = EMERALD_ACCENT

takeaway_pts = [
    ("End-to-End Pipeline: ", "Successfully linked remote telemetry APIs to SQLite caching and four distinct data mining disciplines."),
    ("Methodological Integrity: ", "Zero-fill avoidance, 1.5x IQR Winsorization, and strict target leakage prevention."),
    ("Actionable Intelligence: ", "Uncovers hidden multi-pollutant co-occurrences (Lift > 2.0) and atmospheric archetypes for policymaking.")
]
for k, v in takeaway_pts:
    p = tf_tk.add_paragraph()
    p.text = f"✔ {k}"
    p.font.bold = True
    p.font.size = Pt(11)
    p.font.color.rgb = CYAN_ACCENT
    pr = p.add_run()
    pr.text = v
    pr.font.bold = False
    pr.font.color.rgb = TEXT_LIGHT

# Future Work & Tech Stack on Right
c_future = slide10.shapes.add_textbox(Inches(6.8), Inches(2.7), Inches(4.9), Inches(3.2))
tf_ft = c_future.text_frame
tf_ft.word_wrap = True
p_ft_h = tf_ft.paragraphs[0]
p_ft_h.text = "Future Scope & Technologies:"
p_ft_h.font.name = FONT_TITLE
p_ft_h.font.size = Pt(15)
p_ft_h.font.bold = True
p_ft_h.font.color.rgb = AMBER_ACCENT

future_pts = [
    ("Deep Learning Forecasts: ", "Integrating Bidirectional LSTM & Transformer networks for 72-hour multi-step sequence predictions."),
    ("Edge IoT Sensor Integration: ", "Streaming live MQTT feeds from low-cost hyper-local campus sensor nodes."),
    ("Tech Stack: ", "Python 3.11+ • Scikit-learn • Mlxtend • FastAPI • SQLite3 • Streamlit • Chart.js")
]
for k, v in future_pts:
    p = tf_ft.add_paragraph()
    p.text = f"➔ {k}"
    p.font.bold = True
    p.font.size = Pt(11)
    p.font.color.rgb = AMBER_ACCENT
    pr = p.add_run()
    pr.text = v
    pr.font.bold = False
    pr.font.color.rgb = TEXT_LIGHT

# Bottom Contact Box
bottom_box = slide10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(2.5), Inches(5.9), Inches(8.333), Inches(0.55))
bottom_box.fill.solid()
bottom_box.fill.fore_color.rgb = RGBColor(12, 20, 36)
bottom_box.line.color.rgb = CYAN_ACCENT
bottom_box.line.width = Pt(1)

tf_bb = bottom_box.text_frame
p_bb = tf_bb.paragraphs[0]
p_bb.text = "Repository: github.com/AirInsight • Open-Meteo API • Capstone Presentation 2026"
p_bb.font.name = FONT_BODY
p_bb.font.size = Pt(11)
p_bb.font.color.rgb = TEXT_LIGHT
p_bb.alignment = PP_ALIGN.CENTER

# Save Presentation
output_filename = "AirInsight_AQI_Data_Mining_Presentation.pptx"
prs.save(output_filename)
print(f"Presentation successfully created and saved as: {output_filename}")
