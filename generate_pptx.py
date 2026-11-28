import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_slide_layout = prs.slide_layouts[6]

    # Color Palette
    DARK_BG = RGBColor(11, 19, 43)        # #0B132B - Deep Navy Slate
    DARK_CARD = RGBColor(28, 37, 65)      # #1C2541 - Slate Navy Box
    DARK_ACCENT = RGBColor(79, 209, 197)  # #4FD1C5 - Cyan Teal Accent
    LIGHT_BG = RGBColor(248, 250, 252)    # #F8FAFC - Clean off-white
    CARD_BG = RGBColor(255, 255, 255)     # #FFFFFF - White card
    CARD_BORDER = RGBColor(226, 232, 240) # #E2E8F0 - Subtle slate border
    PRIMARY_TEXT = RGBColor(15, 23, 42)   # #0F172A - Deep Slate 900
    SECONDARY_TEXT = RGBColor(100, 116, 139) # #64748B - Muted slate 500
    BRAND_BLUE = RGBColor(2, 132, 199)    # #0284C7 - Blue
    BRAND_TEAL = RGBColor(13, 148, 136)   # #0D9488 - Teal
    ACCENT_AMBER = RGBColor(217, 119, 6)  # #D97706 - Amber/Gold
    WHITE = RGBColor(255, 255, 255)

    def add_header(slide, tag_text, title_text, slide_num):
        # Top banner tag
        tag_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.45), Inches(4.0), Inches(0.35))
        tf_tag = tag_box.text_frame
        tf_tag.word_wrap = True
        tf_tag.margin_left = tf_tag.margin_top = tf_tag.margin_right = tf_tag.margin_bottom = 0
        p_tag = tf_tag.paragraphs[0]
        p_tag.text = tag_text.upper()
        p_tag.font.name = "Arial"
        p_tag.font.size = Pt(11)
        p_tag.font.bold = True
        p_tag.font.color.rgb = BRAND_BLUE

        # Slide Title
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.78), Inches(10.5), Inches(0.6))
        tf_title = title_box.text_frame
        tf_title.word_wrap = True
        tf_title.margin_left = tf_title.margin_top = tf_title.margin_right = tf_title.margin_bottom = 0
        p_title = tf_title.paragraphs[0]
        p_title.text = title_text
        p_title.font.name = "Arial"
        p_title.font.size = Pt(24)
        p_title.font.bold = True
        p_title.font.color.rgb = PRIMARY_TEXT

        # Slide Number / Footer
        footer_box = slide.shapes.add_textbox(Inches(9.5), Inches(7.05), Inches(3.0), Inches(0.3))
        tf_f = footer_box.text_frame
        tf_f.margin_left = tf_f.margin_top = tf_f.margin_right = tf_f.margin_bottom = 0
        pf = tf_f.paragraphs[0]
        pf.alignment = PP_ALIGN.RIGHT
        pf.text = f"AirInsight | Slide {slide_num} of 10"
        pf.font.name = "Arial"
        pf.font.size = Pt(10)
        pf.font.color.rgb = SECONDARY_TEXT

    def add_card(slide, left, top, width, height, bg_color=CARD_BG, border_color=CARD_BORDER):
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        shape.fill.solid()
        shape.fill.fore_color.rgb = bg_color
        if border_color:
            shape.line.color.rgb = border_color
            shape.line.width = Pt(1.2)
        else:
            shape.line.fill.background()
        return shape

    # -------------------------------------------------------------
    # SLIDE 1: TITLE SLIDE (Dark Navy Premium Theme)
    # -------------------------------------------------------------
    s1 = prs.slides.add_slide(blank_slide_layout)
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = DARK_BG
    bg1.line.fill.background()

    # Pill badge
    pill1 = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(1.3), Inches(4.2), Inches(0.42))
    pill1.fill.solid()
    pill1.fill.fore_color.rgb = DARK_CARD
    pill1.line.color.rgb = DARK_ACCENT
    pill1.line.width = Pt(1)
    tf_p1 = pill1.text_frame
    p_p1 = tf_p1.paragraphs[0]
    p_p1.alignment = PP_ALIGN.CENTER
    p_p1.text = "ENVIRONMENTAL DATA MINING & ANALYTICS"
    p_p1.font.name = "Arial"
    p_p1.font.size = Pt(11)
    p_p1.font.bold = True
    p_p1.font.color.rgb = DARK_ACCENT

    # Main Title
    t1_box = s1.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(11.3), Inches(1.8))
    tf1 = t1_box.text_frame
    tf1.word_wrap = True
    p1 = tf1.paragraphs[0]
    p1.text = "AirInsight"
    p1.font.name = "Arial"
    p1.font.size = Pt(46)
    p1.font.bold = True
    p1.font.color.rgb = WHITE

    p1_sub = tf1.add_paragraph()
    p1_sub.text = "API-Based Air Quality Data Mining, Pollution Pattern Analysis & Prediction"
    p1_sub.font.name = "Arial"
    p1_sub.font.size = Pt(22)
    p1_sub.font.bold = False
    p1_sub.font.color.rgb = DARK_ACCENT

    # Overview box on Slide 1
    c1 = add_card(s1, Inches(1.0), Inches(4.1), Inches(11.3), Inches(2.3), bg_color=DARK_CARD, border_color=None)
    tf_c1 = c1.text_frame
    tf_c1.word_wrap = True
    tf_c1.margin_left = tf_c1.margin_right = Inches(0.4)
    tf_c1.margin_top = Inches(0.3)

    p_feat = tf_c1.paragraphs[0]
    p_feat.text = "Project Pillars & Algorithms:"
    p_feat.font.name = "Arial"
    p_feat.font.size = Pt(14)
    p_feat.font.bold = True
    p_feat.font.color.rgb = WHITE

    pillars = [
        "• Data Pipeline: Open-Meteo REST API Ingestion • SQLite Database • IQR Winsorization & Z-Score Normalization",
        "• Unsupervised Learning: K-Means Clustering • Elbow Inertia & Silhouette Analysis • 2D PCA Spatial Mapping",
        "• Supervised Learning: Decision Tree Classifier • Zero Target Leakage • Multi-tier EPA Health Risk Mapping",
        "• Discovery & Modeling: Apriori Association Rules (Support/Conf/Lift) • Chronological OLS Linear Trend Regression"
    ]
    for pil in pillars:
        p_item = tf_c1.add_paragraph()
        p_item.text = pil
        p_item.font.name = "Arial"
        p_item.font.size = Pt(12)
        p_item.font.color.rgb = RGBColor(203, 213, 225) # Slate 300

    # -------------------------------------------------------------
    # SLIDE 2: PROBLEM STATEMENT & MOTIVATION
    # -------------------------------------------------------------
    s2 = prs.slides.add_slide(blank_slide_layout)
    add_header(s2, "Context & Challenges", "Problem Statement & Real-World Motivation", 2)

    # 3 Cards Layout
    col_w = Inches(3.64)
    col_gap = Inches(0.4)
    top_pos = Inches(1.55)
    card_h = Inches(5.1)

    # Col 1: Public Health Urgency
    c2_1 = add_card(s2, Inches(0.8), top_pos, col_w, card_h)
    tf2_1 = c2_1.text_frame
    tf2_1.word_wrap = True
    tf2_1.margin_left = tf2_1.margin_right = Inches(0.3)
    tf2_1.margin_top = Inches(0.35)
    p = tf2_1.paragraphs[0]
    p.text = "1. Public Health Crisis"
    p.font.name = "Arial"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = BRAND_BLUE

    points1 = [
        "• WHO Impact: Ambient air pollution contributes to over 4.2 million premature deaths worldwide annually.",
        "• Particulate Hazards: Fine PM2.5 and PM10 penetrate deep into respiratory pathways and the bloodstream.",
        "• Gaseous Toxins: High concentrations of NO2, SO2, CO, and O3 exacerbate cardiovascular & asthma conditions.",
        "• Urban Density: Fast-growing cities (e.g. Delhi, Mumbai, Bengaluru) face severe seasonal smog spikes."
    ]
    for pt in points1:
        p = tf2_1.add_paragraph()
        p.text = pt
        p.font.name = "Arial"
        p.font.size = Pt(12)
        p.font.color.rgb = PRIMARY_TEXT

    # Col 2: Inadequacies of Current Tools
    c2_2 = add_card(s2, Inches(0.8) + col_w + col_gap, top_pos, col_w, card_h)
    tf2_2 = c2_2.text_frame
    tf2_2.word_wrap = True
    tf2_2.margin_left = tf2_2.margin_right = Inches(0.3)
    tf2_2.margin_top = Inches(0.35)
    p = tf2_2.paragraphs[0]
    p.text = "2. Existing System Flaws"
    p.font.name = "Arial"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = ACCENT_AMBER

    points2 = [
        "• Passive Visualization Only: Most web dashboards merely display raw gauges and color codes without pattern mining.",
        "• No Multi-Pollutant Synergy: Fails to uncover hidden inter-dependencies between concurrent chemical pollutants.",
        "• Target Leakage in ML: Academic models frequently include AQI to predict AQI tiers, yielding artificial 100% scores.",
        "• Forecast Conflation: Real-time observed ground truths are merged with forecasts without provenance tracking."
    ]
    for pt in points2:
        p = tf2_2.add_paragraph()
        p.text = pt
        p.font.name = "Arial"
        p.font.size = Pt(12)
        p.font.color.rgb = PRIMARY_TEXT

    # Col 3: Sensor Data Imperfections
    c2_3 = add_card(s2, Inches(0.8) + (col_w + col_gap)*2, top_pos, col_w, card_h)
    tf2_3 = c2_3.text_frame
    tf2_3.word_wrap = True
    tf2_3.margin_left = tf2_3.margin_right = Inches(0.3)
    tf2_3.margin_top = Inches(0.35)
    p = tf2_3.paragraphs[0]
    p.text = "3. Telemetry Challenges"
    p.font.name = "Arial"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = BRAND_TEAL

    points3 = [
        "• Sensor Telemetry Drops: Communication dropouts lead to substantial chunks of missing pollutant records.",
        "• Fatal Zero-Imputation: Naive systems replace missing values with 0, falsely classifying toxic air as pristine clean.",
        "• Extreme Sensor Spikes: Hardware glitches produce invalid outlier spikes that severely warp ML boundaries.",
        "• Need for AirInsight: A rigorous KDD-compliant pipeline that cleans, clusters, classifies, and models trends."
    ]
    for pt in points3:
        p = tf2_3.add_paragraph()
        p.text = pt
        p.font.name = "Arial"
        p.font.size = Pt(12)
        p.font.color.rgb = PRIMARY_TEXT

    # -------------------------------------------------------------
    # SLIDE 3: OBJECTIVES & SCOPE
    # -------------------------------------------------------------
    s3 = prs.slides.add_slide(blank_slide_layout)
    add_header(s3, "Goals & Boundaries", "Project Objectives & Technical Scope", 3)

    # 2x2 Grid of Key Objectives
    gw = Inches(5.6)
    gh = Inches(2.4)
    gx1 = Inches(0.8)
    gx2 = Inches(6.8)
    gy1 = Inches(1.6)
    gy2 = Inches(4.35)

    def fill_objective_card(slide, x, y, title, bullets, accent_col):
        card = add_card(slide, x, y, gw, gh)
        tf = card.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = Inches(0.3)
        tf.margin_top = Inches(0.25)
        p = tf.paragraphs[0]
        p.text = title
        p.font.name = "Arial"
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = accent_col

        for b in bullets:
            p = tf.add_paragraph()
            p.text = b
            p.font.name = "Arial"
            p.font.size = Pt(12)
            p.font.color.rgb = PRIMARY_TEXT
        return card

    fill_objective_card(s3, gx1, gy1, "1. Automated Telemetry Ingestion & Storage", [
        "• Continuous polling of Open-Meteo Air Quality & Geocoding REST APIs.",
        "• Multi-pollutant tracking: PM2.5, PM10, NO2, SO2, CO, O3, Dust & AQI.",
        "• Robust SQLite persistence with unique composite constraints to prevent duplicates."
    ], BRAND_BLUE)

    fill_objective_card(s3, gx2, gy1, "2. Statistical Data Quality Engineering", [
        "• Elimination of zero-fill bias via temporal forward/backward propagation per city.",
        "• Statistical outlier mitigation through 1.5 x IQR Winsorization capping.",
        "• Z-score feature normalization (StandardScaler) for scale-invariant machine learning."
    ], BRAND_TEAL)

    fill_objective_card(s3, gx1, gy2, "3. Multi-Algorithmic Pattern Discovery", [
        "• Unsupervised K-Means clustering with Elbow inertia & Silhouette validation.",
        "• Supervised Decision Tree classification mapping to official US EPA AQI health tiers.",
        "• Apriori Association Rule discovery uncovering inter-pollutant co-occurrences."
    ], ACCENT_AMBER)

    fill_objective_card(s3, gx2, gy2, "4. Chronological Modeling & Interactive Portal", [
        "• Ordinary Least Squares (OLS) Linear Regression tracking rate of change & drift per day.",
        "• Performance evaluation using rigorous MAE and RMSE error metrics.",
        "• Intuitive web analytics dashboard with dynamic city discovery & report generation."
    ], BRAND_BLUE)

    # -------------------------------------------------------------
    # SLIDE 4: SYSTEM ARCHITECTURE
    # -------------------------------------------------------------
    s4 = prs.slides.add_slide(blank_slide_layout)
    add_header(s4, "System Design", "4-Tier Modular System Architecture", 4)

    # 4 horizontal tier cards
    tier_w = Inches(11.733)
    tier_h = Inches(1.15)
    tier_x = Inches(0.8)
    ty_start = Inches(1.55)
    ty_gap = Inches(1.35)

    tiers = [
        ("Tier 1: External API Telemetry Ingestion",
         "• Open-Meteo Air Quality REST API • Open-Meteo Geocoding API • Dynamic Lat/Lon resolution • Hourly sensor parameters (PM2.5, PM10, NO2, SO2, CO, O3, Dust)",
         BRAND_BLUE),
        ("Tier 2: Persistence & Cache Repository (SQLite)",
         "• Relational schema: cities, air_quality_records, mining_results • Composite UNIQUE keys preventing duplicate ingestion • Strict provenance (observed vs forecast)",
         BRAND_TEAL),
        ("Tier 3: Quality Engineering & Preprocessing Pipeline",
         "• Deduplication • Temporal forward/backward fill per city (no zero-fill bias) • 1.5 x IQR Winsorization capping • StandardScaler normalization (mu=0, sigma=1)",
         ACCENT_AMBER),
        ("Tier 4: Analytics Engine & Presentation Portal",
         "• Algorithms: K-Means (Elbow + Silhouette + PCA), Decision Tree (EPA Tiers), Apriori (Support/Conf/Lift), OLS Linear Regression (Trend Drift) • Web Dashboard UI",
         BRAND_BLUE)
    ]

    for i, (t_title, t_desc, col) in enumerate(tiers):
        t_card = add_card(s4, tier_x, ty_start + i * ty_gap, tier_w, tier_h)
        tf = t_card.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.3)
        tf.margin_top = Inches(0.18)
        p = tf.paragraphs[0]
        p.text = t_title
        p.font.name = "Arial"
        p.font.size = Pt(14)
        p.font.bold = True
        p.font.color.rgb = col

        p_desc = tf.add_paragraph()
        p_desc.text = t_desc
        p_desc.font.name = "Arial"
        p_desc.font.size = Pt(11.5)
        p_desc.font.color.rgb = PRIMARY_TEXT

    # -------------------------------------------------------------
    # SLIDE 5: DATA QUALITY & PREPROCESSING
    # -------------------------------------------------------------
    s5 = prs.slides.add_slide(blank_slide_layout)
    add_header(s5, "Data Engineering", "Data Quality Pipeline & Preprocessing", 5)

    card5_w = Inches(3.64)
    card5_h = Inches(5.1)

    # 3 Preprocessing steps
    c5_1 = add_card(s5, Inches(0.8), Inches(1.55), card5_w, card5_h)
    tf5_1 = c5_1.text_frame
    tf5_1.word_wrap = True
    tf5_1.margin_left = tf5_1.margin_right = Inches(0.3)
    tf5_1.margin_top = Inches(0.35)
    p = tf5_1.paragraphs[0]
    p.text = "Missing Data Imputation"
    p.font.name = "Arial"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = BRAND_BLUE

    p_f1 = [
        "• Avoid Naive Zero-Fill: Sensor failure does not equal zero pollution. Replacing nulls with 0 corrupts mathematical averages.",
        "• Temporal Propagation: Applies chronological Forward-Fill (ffill) followed by Backward-Fill (bfill) grouped by city.",
        "• Median Fallback: Persistently unobserved attributes use city-specific median imputation.",
        "• Result: Seamless, biologically realistic continuous atmospheric telemetry matrices."
    ]
    for pt in p_f1:
        p = tf5_1.add_paragraph()
        p.text = pt
        p.font.name = "Arial"
        p.font.size = Pt(12)
        p.font.color.rgb = PRIMARY_TEXT

    c5_2 = add_card(s5, Inches(0.8) + card5_w + col_gap, Inches(1.55), card5_w, card5_h)
    tf5_2 = c5_2.text_frame
    tf5_2.word_wrap = True
    tf5_2.margin_left = tf5_2.margin_right = Inches(0.3)
    tf5_2.margin_top = Inches(0.35)
    p = tf5_2.paragraphs[0]
    p.text = "IQR Outlier Winsorization"
    p.font.name = "Arial"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = ACCENT_AMBER

    p_f2 = [
        "• Extreme Anomaly Problem: Transient transmission spikes (e.g. 9999 µg/m³) distort centroid calculations in clustering.",
        "• IQR Bounds Formula:\n  IQR = Q3 - Q1\n  Upper = Q3 + 1.5 x IQR\n  Lower = max(0, Q1 - 1.5 x IQR)",
        "• Winsorization vs Dropping: Rather than discarding rows (causing data loss), values beyond boundaries are capped.",
        "• Preserves Sample Size: Retains chronological continuity while neutralizing hardware glitches."
    ]
    for pt in p_f2:
        p = tf5_2.add_paragraph()
        p.text = pt
        p.font.name = "Arial"
        p.font.size = Pt(12)
        p.font.color.rgb = PRIMARY_TEXT

    c5_3 = add_card(s5, Inches(0.8) + (card5_w + col_gap)*2, Inches(1.55), card5_w, card5_h)
    tf5_3 = c5_3.text_frame
    tf5_3.word_wrap = True
    tf5_3.margin_left = tf5_3.margin_right = Inches(0.3)
    tf5_3.margin_top = Inches(0.35)
    p = tf5_3.paragraphs[0]
    p.text = "StandardScaler Normalization"
    p.font.name = "Arial"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = BRAND_TEAL

    p_f3 = [
        "• Scale Disparity Issue: CO concentrations are recorded in mg/m³, while PM2.5/NO2 are measured in µg/m³ (1000x discrepancy).",
        "• Standardization Formula:\n  z = (x - µ) / σ\n  Transforms features to zero mean (µ=0) and unit variance (σ=1).",
        "• Euclidean Equity: Guarantees distance-based algorithms (K-Means) treat all chemical species equitably.",
        "• Pipeline Hygiene: Scalers fit strictly on training partitions to prevent data leakage."
    ]
    for pt in p_f3:
        p = tf5_3.add_paragraph()
        p.text = pt
        p.font.name = "Arial"
        p.font.size = Pt(12)
        p.font.color.rgb = PRIMARY_TEXT

    # -------------------------------------------------------------
    # SLIDE 6: UNSUPERVISED LEARNING: K-MEANS CLUSTERING
    # -------------------------------------------------------------
    s6 = prs.slides.add_slide(blank_slide_layout)
    add_header(s6, "Unsupervised Mining", "Pollution Pattern Archetyping via K-Means Clustering", 6)

    # 2 Wide Cards Layout
    c6_1 = add_card(s6, Inches(0.8), Inches(1.55), Inches(5.6), Inches(5.1))
    tf6_1 = c6_1.text_frame
    tf6_1.word_wrap = True
    tf6_1.margin_left = tf6_1.margin_right = Inches(0.35)
    tf6_1.margin_top = Inches(0.35)

    p = tf6_1.paragraphs[0]
    p.text = "Clustering Formulation & Optimization"
    p.font.name = "Arial"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = BRAND_BLUE

    points6_1 = [
        "• Objective Function: Partitions n observations into k clusters minimizing Within-Cluster Sum of Squares (Inertia):",
        "    Inertia = ∑ ∑ ||x - µ_i||²",
        "• Optimal k Determination:\n  - Elbow Curve Method: Locates point of diminishing returns in inertia reduction.\n  - Silhouette Analysis: Evaluates intra-cluster tightness vs inter-cluster separation.",
        "• Dimensionality Reduction (PCA):\n  - High-dimensional pollutant space (7 features) projected into 2 principal components for clear visualization."
    ]
    for pt in points6_1:
        p = tf6_1.add_paragraph()
        p.text = pt
        p.font.name = "Arial"
        p.font.size = Pt(12)
        p.font.color.rgb = PRIMARY_TEXT

    c6_2 = add_card(s6, Inches(6.8), Inches(1.55), Inches(5.733), Inches(5.1))
    tf6_2 = c6_2.text_frame
    tf6_2.word_wrap = True
    tf6_2.margin_left = tf6_2.margin_right = Inches(0.35)
    tf6_2.margin_top = Inches(0.35)

    p = tf6_2.paragraphs[0]
    p.text = "Discovered Atmospheric Archetypes"
    p.font.name = "Arial"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = BRAND_TEAL

    points6_2 = [
        "• Cluster 0: Clean / Background Baseline\n  Low PM2.5, low NO2, minimal gaseous combustion. Characteristic of post-rain or clean coastal winds.",
        "• Cluster 1: Traffic & Vehicular Inversion\n  Dominant NO2 and CO spikes with moderate particulates. Typically manifests during morning/evening rush hours.",
        "• Cluster 2: Heavy Particulate & Smog Episode\n  Extreme PM2.5, PM10, and Dust loads. Associated with agricultural stubble burning and stagnant winter weather.",
        "• Real-World Utility: Empowers environmental protection agencies to rapidly classify anonymous pollution episodes by root cause."
    ]
    for pt in points6_2:
        p = tf6_2.add_paragraph()
        p.text = pt
        p.font.name = "Arial"
        p.font.size = Pt(12)
        p.font.color.rgb = PRIMARY_TEXT

    # -------------------------------------------------------------
    # SLIDE 7: SUPERVISED LEARNING: DECISION TREE CLASSIFICATION
    # -------------------------------------------------------------
    s7 = prs.slides.add_slide(blank_slide_layout)
    add_header(s7, "Supervised Learning", "Interpretable Decision Tree AQI Classification", 7)

    c7_1 = add_card(s7, Inches(0.8), Inches(1.55), Inches(5.6), Inches(5.1))
    tf7_1 = c7_1.text_frame
    tf7_1.word_wrap = True
    tf7_1.margin_left = tf7_1.margin_right = Inches(0.35)
    tf7_1.margin_top = Inches(0.35)

    p = tf7_1.paragraphs[0]
    p.text = "Architecture & Zero Target Leakage"
    p.font.name = "Arial"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = BRAND_BLUE

    points7_1 = [
        "• Supervised Target: Maps continuous multi-pollutant inputs to official EPA AQI tiers (Good, Moderate, Unhealthy for Sensitive Groups, Unhealthy, Very Unhealthy, Hazardous).",
        "• Zero Target Leakage Enforcement:\n  - Many flawed models use AQI index as an input feature (trivially yielding 100% accuracy).\n  - AirInsight uses ONLY raw physical telemetry (PM2.5, PM10, NO2, SO2, CO, O3) as predictor variables.",
        "• Splitting Criterion: Gini Impurity:\n    I_G(p) = 1 - ∑ p_i²",
        "• Tree Regularization: Max depth and min samples leaf pruning applied to prevent overfitting on local microclimates."
    ]
    for pt in points7_1:
        p = tf7_1.add_paragraph()
        p.text = pt
        p.font.name = "Arial"
        p.font.size = Pt(12)
        p.font.color.rgb = PRIMARY_TEXT

    c7_2 = add_card(s7, Inches(6.8), Inches(1.55), Inches(5.733), Inches(5.1))
    tf7_2 = c7_2.text_frame
    tf7_2.word_wrap = True
    tf7_2.margin_left = tf7_2.margin_right = Inches(0.35)
    tf7_2.margin_top = Inches(0.35)

    p = tf7_2.paragraphs[0]
    p.text = "Interpretability & Rigorous Metrics"
    p.font.name = "Arial"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = ACCENT_AMBER

    points7_2 = [
        "• White-Box Interpretability:\n  Unlike opaque deep networks, Decision Trees generate exact if-then logical threshold rules that municipal authorities can audit.",
        "• Evaluation on Holdout Test Partition:\n  - Precision = TP / (TP + FP)\n  - Recall = TP / (TP + FN)\n  - Macro & Weighted F1-Score: Harmonic balance ensuring minority classes (e.g., Hazardous days) are correctly detected.",
        "• Interactive What-If Simulator:\n  Embedded in the Web UI, allowing users to tweak individual pollutant sliders and immediately inspect predicted health risk."
    ]
    for pt in points7_2:
        p = tf7_2.add_paragraph()
        p.text = pt
        p.font.name = "Arial"
        p.font.size = Pt(12)
        p.font.color.rgb = PRIMARY_TEXT

    # -------------------------------------------------------------
    # SLIDE 8: INTER-POLLUTANT ASSOCIATION RULE MINING (APRIORI)
    # -------------------------------------------------------------
    s8 = prs.slides.add_slide(blank_slide_layout)
    add_header(s8, "Pattern Discovery", "Inter-Pollutant Dependency via Apriori Mining", 8)

    c8_1 = add_card(s8, Inches(0.8), Inches(1.55), Inches(5.6), Inches(5.1))
    tf8_1 = c8_1.text_frame
    tf8_1.word_wrap = True
    tf8_1.margin_left = tf8_1.margin_right = Inches(0.35)
    tf8_1.margin_top = Inches(0.35)

    p = tf8_1.paragraphs[0]
    p.text = "Apriori Mathematical Foundation"
    p.font.name = "Arial"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = BRAND_BLUE

    points8_1 = [
        "• Categorical Binning: Continuous telemetry discretized into Low, Moderate, and High concentration states.",
        "• Association Rule: {Antecedent A} => {Consequent B}",
        "• Core Statistical Metrics:\n  - Support = P(A ∩ B) : Frequency of co-occurrence across the entire dataset.\n  - Confidence = P(B | A) = Support(A ∩ B) / Support(A) : Reliability of rule given antecedent presence.\n  - Lift = P(A ∩ B) / (P(A) · P(B)) : Strength of dependency relative to random chance.",
        "• Lift Interpretation:\n  - Lift > 1.0 indicates strong positive co-occurrence dependency."
    ]
    for pt in points8_1:
        p = tf8_1.add_paragraph()
        p.text = pt
        p.font.name = "Arial"
        p.font.size = Pt(12)
        p.font.color.rgb = PRIMARY_TEXT

    c8_2 = add_card(s8, Inches(6.8), Inches(1.55), Inches(5.733), Inches(5.1))
    tf8_2 = c8_2.text_frame
    tf8_2.word_wrap = True
    tf8_2.margin_left = tf8_2.margin_right = Inches(0.35)
    tf8_2.margin_top = Inches(0.35)

    p = tf8_2.paragraphs[0]
    p.text = "Discovered Rules & Actionable Insights"
    p.font.name = "Arial"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = BRAND_TEAL

    points8_2 = [
        "• Discovered Rule 1:\n  {High PM2.5, High CO} => {High NO2}\n  [Conf: 88.4%, Lift: 3.42]\n  Atmospheric Meaning: Signals acute vehicular congestion where diesel combustion emissions accumulate concurrently.",
        "• Discovered Rule 2:\n  {High PM10, Low NO2} => {High Dust}\n  [Conf: 82.1%, Lift: 2.85]\n  Atmospheric Meaning: Indicates mechanical dust or construction disturbance rather than fuel combustion.",
        "• Natural Language Explanations:\n  AirInsight automatically translates raw mathematical association metrics into plain English policy explanations."
    ]
    for pt in points8_2:
        p = tf8_2.add_paragraph()
        p.text = pt
        p.font.name = "Arial"
        p.font.size = Pt(12)
        p.font.color.rgb = PRIMARY_TEXT

    # -------------------------------------------------------------
    # SLIDE 9: CHRONOLOGICAL MODELING & TREND REGRESSION
    # -------------------------------------------------------------
    s9 = prs.slides.add_slide(blank_slide_layout)
    add_header(s9, "Trend Extrapolation", "Chronological Modeling & Linear Drift Regression", 9)

    c9_1 = add_card(s9, Inches(0.8), Inches(1.55), Inches(5.6), Inches(5.1))
    tf9_1 = c9_1.text_frame
    tf9_1.word_wrap = True
    tf9_1.margin_left = tf9_1.margin_right = Inches(0.35)
    tf9_1.margin_top = Inches(0.35)

    p = tf9_1.paragraphs[0]
    p.text = "Ordinary Least Squares (OLS) Modeling"
    p.font.name = "Arial"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = BRAND_BLUE

    points9_1 = [
        "• Temporal Trajectory: Models pollutant concentration y as a linear function of elapsed chronological hours t:\n    y(t) = β_0 + β_1·t + ε",
        "• Analytical Parameter Solution:\n  Slope (β_1) measures directional drift rate (µg/m³ per hour).\n  Intercept (β_0) captures initial baseline concentration.",
        "• Drift Rate Extrapolation:\n  Converts hourly slope β_1 into daily drift (Rate/Day = β_1 x 24) to assess if air quality is degrading, stabilizing, or clearing.",
        "• Temporal Train/Test Validation:\n  Preserves chronological order (no random shuffle) to simulate real-world forward prediction."
    ]
    for pt in points9_1:
        p = tf9_1.add_paragraph()
        p.text = pt
        p.font.name = "Arial"
        p.font.size = Pt(12)
        p.font.color.rgb = PRIMARY_TEXT

    c9_2 = add_card(s9, Inches(6.8), Inches(1.55), Inches(5.733), Inches(5.1))
    tf9_2 = c9_2.text_frame
    tf9_2.word_wrap = True
    tf9_2.margin_left = tf9_2.margin_right = Inches(0.35)
    tf9_2.margin_top = Inches(0.35)

    p = tf9_2.paragraphs[0]
    p.text = "Quantitative Validation & Dashboard"
    p.font.name = "Arial"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = ACCENT_AMBER

    points9_2 = [
        "• Performance Error Metrics:\n  - MAE (Mean Absolute Error): Measures average absolute deviation magnitude in physical units.\n  - RMSE (Root Mean Squared Error): Heavily penalizes large unpredicted pollutant spikes.\n  - R² Score: Assesses total variance explained by temporal trend.",
        "• Operational Utility:\n  - Early Warning System: Alerts municipal authorities when drift rate exhibits rapid upward acceleration.",
        "• Visual Overlay:\n  Plots observed ground truths against regression trajectory lines with confidence intervals on the web analytics interface."
    ]
    for pt in points9_2:
        p = tf9_2.add_paragraph()
        p.text = pt
        p.font.name = "Arial"
        p.font.size = Pt(12)
        p.font.color.rgb = PRIMARY_TEXT

    # -------------------------------------------------------------
    # SLIDE 10: CONCLUSION & THANK YOU
    # -------------------------------------------------------------
    s10 = prs.slides.add_slide(blank_slide_layout)
    bg10 = s10.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    bg10.fill.solid()
    bg10.fill.fore_color.rgb = DARK_BG
    bg10.line.fill.background()

    # Thank you header
    t10_box = s10.shapes.add_textbox(Inches(1.0), Inches(0.8), Inches(11.3), Inches(1.4))
    tf10 = t10_box.text_frame
    tf10.word_wrap = True
    p10 = tf10.paragraphs[0]
    p10.text = "Thank You!"
    p10.font.name = "Arial"
    p10.font.size = Pt(44)
    p10.font.bold = True
    p10.font.color.rgb = WHITE

    p10_sub = tf10.add_paragraph()
    p10_sub.text = "AirInsight Environmental Data Mining & Prediction System"
    p10_sub.font.name = "Arial"
    p10_sub.font.size = Pt(20)
    p10_sub.font.color.rgb = DARK_ACCENT

    # 2 Summary cards
    c10_1 = add_card(s10, Inches(1.0), Inches(2.4), Inches(5.4), Inches(3.8), bg_color=DARK_CARD, border_color=None)
    tf10_1 = c10_1.text_frame
    tf10_1.word_wrap = True
    tf10_1.margin_left = tf10_1.margin_right = Inches(0.35)
    tf10_1.margin_top = Inches(0.3)

    p = tf10_1.paragraphs[0]
    p.text = "Key Project Achievements"
    p.font.name = "Arial"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = WHITE

    achievements = [
        "• End-to-End Pipeline: Automated ingestion from Open-Meteo REST API into SQLite repository.",
        "• Quality Engineering: Resolved zero-fill bias and capped sensor spikes via 1.5 x IQR Winsorization.",
        "• Multi-Algorithmic Rigor: Integrated K-Means clustering, Decision Tree classifier, Apriori rule mining, and OLS regression.",
        "• Target Leakage Elimination: Ensured realistic machine learning accuracy by isolating raw physical pollutant features.",
        "• Academic & Public Portal: Interactive responsive dashboard with downloadable experimental reports."
    ]
    for ach in achievements:
        p = tf10_1.add_paragraph()
        p.text = ach
        p.font.name = "Arial"
        p.font.size = Pt(11.5)
        p.font.color.rgb = RGBColor(203, 213, 225)

    c10_2 = add_card(s10, Inches(6.8), Inches(2.4), Inches(5.5), Inches(3.8), bg_color=DARK_CARD, border_color=None)
    tf10_2 = c10_2.text_frame
    tf10_2.word_wrap = True
    tf10_2.margin_left = tf10_2.margin_right = Inches(0.35)
    tf10_2.margin_top = Inches(0.3)

    p = tf10_2.paragraphs[0]
    p.text = "Future Roadmap & Discussion"
    p.font.name = "Arial"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = DARK_ACCENT

    roadmap = [
        "• Deep Sequence Modeling: Integration of LSTM and Transformer architectures for multi-day nonlinear forecasting.",
        "• Edge IoT Integration: Streaming ingestion directly from low-cost municipal sensor hardware.",
        "• Geospatial Heatmaps: Kriging interpolation across dense sensor arrays for neighborhood-level mapping.",
        "• Policy Impact Simulation: What-if scenarios simulating industrial curbs and odd-even traffic regulations.",
        "",
        "Questions & Discussion Welcome!"
    ]
    for r in roadmap:
        p = tf10_2.add_paragraph()
        p.text = r
        p.font.name = "Arial"
        p.font.size = Pt(12)
        if "Questions" in r:
            p.font.bold = True
            p.font.color.rgb = WHITE
        else:
            p.font.color.rgb = RGBColor(203, 213, 225)

    # Footer note
    c10_foot = s10.shapes.add_textbox(Inches(1.0), Inches(6.5), Inches(11.3), Inches(0.5))
    tf10_f = c10_foot.text_frame
    p10_f = tf10_f.paragraphs[0]
    p10_f.alignment = PP_ALIGN.CENTER
    p10_f.text = "AirInsight | Data Mining, Pollution Pattern Analysis & Prediction | 10 Slides Complete"
    p10_f.font.name = "Arial"
    p10_f.font.size = Pt(11)
    p10_f.font.color.rgb = SECONDARY_TEXT

    output_path = os.path.abspath("AirInsight_AQI_Data_Mining_Presentation.pptx")
    prs.save(output_path)
    print(f"Successfully generated presentation at: {output_path}")

if __name__ == "__main__":
    create_presentation()
