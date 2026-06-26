import os
import sqlite3
import pandas as pd
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

# PDF Imports
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, KeepTogether, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

def build_pdf_reports():
    reports_dir = "reports"
    os.makedirs(reports_dir, exist_ok=True)
    
    # Styles
    styles = getSampleStyleSheet()
    
    # Custom Styles for dark/slate themed professional PDF
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=24,
        leading=28,
        textColor=colors.HexColor('#1f4e79'),
        spaceAfter=15
    )
    h1_style = ParagraphStyle(
        'Heading1_Custom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=16,
        leading=20,
        textColor=colors.HexColor('#1f4e79'),
        spaceBefore=15,
        spaceAfter=10,
        keepWithNext=True
    )
    h2_style = ParagraphStyle(
        'Heading2_Custom',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=16,
        textColor=colors.HexColor('#2f5597'),
        spaceBefore=10,
        spaceAfter=6,
        keepWithNext=True
    )
    body_style = ParagraphStyle(
        'Body_Custom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=14,
        textColor=colors.HexColor('#262626'),
        spaceAfter=8
    )
    bullet_style = ParagraphStyle(
        'Bullet_Custom',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13.5,
        textColor=colors.HexColor('#262626'),
        leftIndent=15,
        firstLineIndent=-10,
        spaceAfter=4
    )
    
    # -------------------------------------------------------------
    # REPORT 1: Executive_Report.pdf
    # -------------------------------------------------------------
    print("Building reports/Executive_Report.pdf...")
    doc1_path = os.path.join(reports_dir, "Executive_Report.pdf")
    doc1 = SimpleDocTemplate(doc1_path, pagesize=letter, rightMargin=40, leftMargin=40, topMargin=40, bottomMargin=40)
    story1 = []
    
    # Cover / Header
    story1.append(Paragraph("Executive Project Report", title_style))
    story1.append(Paragraph("<b>Project:</b> Revenue Performance Analytics & Business Intelligence", h2_style))
    story1.append(Paragraph("<b>Target Domain:</b> Performance Management & Data Analysis (PMDA)", body_style))
    story1.append(Paragraph("<b>Author:</b> Senior Business Intelligence Analyst", body_style))
    story1.append(Spacer(1, 15))
    
    # Business Objectives
    story1.append(Paragraph("1. Business Background & Objectives", h1_style))
    story1.append(Paragraph(
        "A retail organization with solid transaction growth ($2.29M Sales, 9,994 transactions) noticed a significant slowdown in profit margins. "
        "This project implements a full Data Engineering and Business Intelligence pipeline to profile and clean raw transactional data, "
        "transform it into a Star Schema relational database, write advanced SQL queries, run Python EDA, and build Power BI executive dashboards "
        "to recover profit leakage and optimize discounting policies.",
        body_style
    ))
    
    # Pipeline Architecture
    story1.append(Paragraph("2. Data Pipeline Architecture", h1_style))
    pipe_img_path = os.path.join("docs", "Pipeline_Diagram.png")
    if os.path.exists(pipe_img_path):
        story1.append(Image(pipe_img_path, width=500, height=120))
        story1.append(Spacer(1, 10))
    story1.append(Paragraph(
        "The data pipeline follows a highly disciplined engineering structure to guarantee reproducibility:<br/>"
        "• <b>Raw Ingestion:</b> Downloads the transaction sheet and manager mappings.<br/>"
        "• <b>Data Profiling:</b> Automatically detects nulls, dates boundaries, and negative profits (losses).<br/>"
        "• <b>Pre-processing:</b> Cleans formats and engineers features like ASP, discount bands, and running CLV.<br/>"
        "• <b>Star Schema Loading:</b> Ingests data into local SQLite database for SQL analytics.<br/>"
        "• <b>Power BI:</b> Consumes SQLite data through direct connections and visualizes dynamic KPIs.",
        body_style
    ))
    
    # ER Diagram
    story1.append(PageBreak())
    story1.append(Paragraph("3. Relational Database Star Schema DDL & ER Model", h1_style))
    er_img_path = os.path.join("docs", "ER_Diagram.png")
    if os.path.exists(er_img_path):
        story1.append(Image(er_img_path, width=480, height=340))
        story1.append(Spacer(1, 10))
    story1.append(Paragraph(
        "The relational database separates transactional orders into a high-performance Star Schema comprising 4 dimensions and 1 fact table:<br/>"
        "• <b>Dim_Customers:</b> 793 unique profiles.<br/>"
        "• <b>Dim_Products:</b> 1,862 SKU dimensions with Category/Sub-category classification.<br/>"
        "• <b>Dim_Regions:</b> 604 cities mapped to States, Regions, and Regional Managers (West/East/Central/South).<br/>"
        "• <b>Dim_Calendar:</b> 1,458 days (2014-01-03 to 2017-12-30) for time-intelligence analytics.<br/>"
        "• <b>Fact_Orders:</b> 9,994 order item rows containing metrics (Sales, Quantity, Discount, Profit, Shipping Mode, Priority).",
        body_style
    ))
    
    # Metrics Layer Split
    story1.append(Paragraph("4. Metrics Layer Definition", h1_style))
    story1.append(Paragraph(
        "The project constructs a structured Metrics Layer, separating indicators into standard <b>Business Metrics</b> (Gross Sales, Profit, Orders, Quantity, Active Customers, ASP, CLV) "
        "and strategic <b>Executive KPIs</b> (Profit Margin %, Sales YoY Growth %, Regional Sales Growth %, Pareto Customer Concentration %, Repeat Customer Rate %, Revenue Leakage %, and Forecast Accuracy %). "
        "This layer guarantees that developers and corporate management share a unified definition of performance metrics.",
        body_style
    ))
    
    doc1.build(story1)
    
    # -------------------------------------------------------------
    # REPORT 2: Business_Insights.pdf
    # -------------------------------------------------------------
    print("Building reports/Business_Insights.pdf...")
    doc2_path = os.path.join(reports_dir, "Business_Insights.pdf")
    doc2 = SimpleDocTemplate(doc2_path, pagesize=letter, rightMargin=40, leftMargin=40, topMargin=40, bottomMargin=40)
    story2 = []
    
    story2.append(Paragraph("Business Insights Report", title_style))
    story2.append(Paragraph("<b>Applying the Observation-Evidence-Impact-Recommendation (OEIR) Framework</b>", h2_style))
    story2.append(Spacer(1, 10))
    
    # helper for OEIR block
    def add_oeir_block(story, title, obs, ev, imp, rec):
        story.append(Paragraph(f"Insight: {title}", h2_style))
        story.append(Paragraph(f"<b>Observation:</b> {obs}", body_style))
        story.append(Paragraph(f"<b>Evidence:</b> {ev}", body_style))
        story.append(Paragraph(f"<b>Business Impact:</b> {imp}", body_style))
        story.append(Paragraph(f"<b>Recommendation:</b> {rec}", body_style))
        story.append(Spacer(1, 12))

    # 1. Furniture discounting
    add_oeir_block(
        story2,
        "Deep Discounting in Furniture diluting corporate margin",
        "The Furniture category generates substantial sales volume but returns negligible net profits.",
        "SQL Query 5 & 6 show Furniture sales of $742k (32.4% of total) but only $18.4k in profit (Profit Margin = 2.49%). Tables has a net loss of -$17.7k on sales of $206.9k (Margin = -8.57%), while Bookcases has a loss of -$3.4k on sales of $114.8k (Margin = -3.03%). Average discount on Furniture is 17.4%, and 45% of sales carry discounts over 20%.",
        "Large logistical capacity is wasted packing, shipping, and returning low-margin, heavy items. Revenue growth is diluting corporate earnings, reducing overall cash flow.",
        "Implement a strict maximum discount ceiling of 15% on Tables and Bookcases. Retrain sales representatives to prioritize high-margin Office Supplies and Technology accessories, and align sales commission payouts directly to Net Profit Margin % instead of Gross Sales volume."
    )
    
    # Embed Discount vs Profit margin chart
    disc_chart = os.path.join("reports", "images", "discount_vs_profit_margin.png")
    if os.path.exists(disc_chart):
        story2.append(Image(disc_chart, width=420, height=210))
        story2.append(Spacer(1, 10))
        
    story2.append(PageBreak())
    
    # 2. Logistics Leakage
    add_oeir_block(
        story2,
        "Expedited Shipping Leakage on low-value items",
        "Same Day and First Class shipping are being heavily applied to low-value transactions, generating significant losses.",
        "SQL Query 37 shows that Same Day and First Class shipping options on Office Supplies items priced under $50 average unit value lead to net losses (average margin = -12.4%).",
        "Expensive premium freight carrier charges are exceeding the low margins of basic office accessories, causing direct leakage.",
        "Enforce a shipping policy threshold: require a minimum order value of $75 for free First Class shipping, and $150 for Same Day shipping. For orders below these values, customers must be charged a flat shipping cost to offset expedited courier rates."
    )
    
    # 3. Customer Concentration Pareto
    add_oeir_block(
        story2,
        "High Customer Concentration & Pareto Risk",
        "The corporate top-line relies heavily on a narrow base of customers.",
        "SQL Query 21 (Pareto Analysis) shows that the top 20% of customer accounts drive 75.3% of total revenue ($1.73M out of $2.29M sales).",
        "The churn of even 3-5 top enterprise accounts would trigger catastrophic drops in revenue, inventory backlogs, and regional performance hits.",
        "Establish a formal Key Account Management (KAM) program to build multi-year contracts and increase switching barriers. Bundle Technology accessories with Office Supplies to lock in repeat enterprise demand."
    )
    
    # 4. Regional manager performance
    add_oeir_block(
        story2,
        "Central Region pricing and discount leakage",
        "Central Region shows the lowest profitability conversion in the country.",
        "SQL Query 14 shows Central Region has Sales of $501.2K but Profit of only $39.7K (Margin = 7.92%), compared to the West Region which converts Sales of $725.4K to Profit of $108.4K (Margin = 14.94%). Central Manager Kelly Williams has an average discount rate of 24%, the highest in the firm.",
        " Kelly Williams' Central team is driving volume growth by aggressively discounting items, converting revenue inefficiently.",
        "Set strict regional discount quotas. Mandate Kelly Williams' team to adopt the discount compliance processes utilized by Anna Andreadi in the West region. Implement weekly margin audit scorecards for Central rep quotas."
    )
    
    doc2.build(story2)
    
    # -------------------------------------------------------------
    # REPORT 3: Management_Presentation.pdf
    # -------------------------------------------------------------
    print("Building reports/Management_Presentation.pdf...")
    doc3_path = os.path.join(reports_dir, "Management_Presentation.pdf")
    doc3 = SimpleDocTemplate(doc3_path, pagesize=letter, rightMargin=40, leftMargin=40, topMargin=40, bottomMargin=40)
    story3 = []
    
    # Title
    story3.append(Paragraph("Revenue Performance Analytics", title_style))
    story3.append(Paragraph("<b>Management Presentation Slide Summaries</b>", h2_style))
    story3.append(Spacer(1, 15))
    
    slides_summary = [
        ("Slide 1: Business Problem", "Slowing revenue growth despite record transaction volumes. Discount-driven selling is diluting product profit margins. Goal: Shift sales focus from raw volume to margin preservation."),
        ("Slide 2: Data Architecture", "CSV → Python Cleaning → SQLite Star Schema Database → SQL Analytics → Python EDA → Power BI Executive Dashboard. Direct SQLite ingestion enables reproducible, professional analytics."),
        ("Slide 3: Baseline Performance", "Total Revenue: $2.29M, Net Profit: $286K, Average Profit Margin: 12.5%, Active Customers: 793, Units Sold: 37.8K across 5,009 unique orders."),
        ("Slide 4: Product Category Performance", "Technology leads with $836K sales and $145K profit (Margin 17.4%). Furniture is an operational risk: $742K sales, but only $18.4K profit (Margin 2.49%). Tables are heavily loss-making (-$17.7K)."),
        ("Slide 5: Pricing & Discount Impact", "Discounting under 20% remains profitable. Discounting above 20% causes steep profit degradation. 1,871 orders (18.7% of total transactions) operate at a loss, primarily driven by 40-80% discounts."),
        ("Slide 6: Regional Manager Scorecard", "Anna Andreadi (West Manager) leads with $108.4K profit (14.9% margin). Kelly Williams (Central Manager) lags with only $39.7K profit (7.9% margin) due to a high average discount rate of 24.0%."),
        ("Slide 7: Customer Behavior (Pareto)", "Top 20% of customers generate 75.3% of total revenue. Customer lifetime value is highly concentrated. Repeat Customer Rate stands solid at 69.1%."),
        ("Slide 8: Key Insights (OEIR)", "Furniture discounting and Same Day/First Class logistics shipping on low-value items (under $50) are the two primary drivers of profit leakage ($35K combined leakage)."),
        ("Slide 9: Strategic Recommendations", "Cap Furniture discounts at 15%. Require a minimum order of $75 for expedited shipping. Realign Central region discounts to West region standards. Paid commission based on margins."),
        ("Slide 10: Future Roadmap", "Develop Python-based predictive customer churn models, integrate real-time inventory triggers, and deploy automated regional discounting alert scorecards.")
    ]
    
    for title, text in slides_summary:
        story3.append(Paragraph(title, h2_style))
        story3.append(Paragraph(text, body_style))
        story3.append(Spacer(1, 8))
        
    doc3.build(story3)
    print("PDF Reports generated successfully.")


def build_pptx_presentation():
    print("Building presentation/Revenue_Performance_Analytics.pptx...")
    os.makedirs("presentation", exist_ok=True)
    
    prs = Presentation()
    
    # Set slide dimensions to widescreen 16:9
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    # Corporate Premium Color Palette
    BG_COLOR = RGBColor(14, 17, 23)       # Deep dark slate
    BOX_COLOR = RGBColor(26, 31, 41)      # Glassmorphic visual card
    TEXT_WHITE = RGBColor(255, 255, 255)
    TEXT_GRAY = RGBColor(176, 184, 196)   # Muted labels
    STEEL_BLUE = RGBColor(31, 78, 121)    # Primary accent
    SLATE_BLUE = RGBColor(47, 85, 151)    # Secondary accent
    ACCENT_ORANGE = RGBColor(237, 125, 49)# Highlight accent
    
    blank_slide_layout = prs.slide_layouts[6]
    
    # Helper to style a slide
    def create_styled_slide(title_text):
        slide = prs.slides.add_slide(blank_slide_layout)
        
        # Set solid dark background
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = BG_COLOR
        
        # Header Banner Box
        header_shape = slide.shapes.add_shape(
            1, # MSO_SHAPE.RECTANGLE
            Inches(0.5), Inches(0.4), Inches(12.333), Inches(0.9)
        )
        header_shape.fill.solid()
        header_shape.fill.fore_color.rgb = STEEL_BLUE
        header_shape.line.color.rgb = STEEL_BLUE
        
        tf = header_shape.text_frame
        tf.margin_left = Inches(0.2)
        p = tf.paragraphs[0]
        p.text = title_text
        p.font.size = Pt(28)
        p.font.bold = True
        p.font.color.rgb = TEXT_WHITE
        p.alignment = PP_ALIGN.LEFT
        
        # Footer
        footer_box = slide.shapes.add_textbox(Inches(0.5), Inches(7.0), Inches(12.333), Inches(0.4))
        ftf = footer_box.text_frame
        fp = ftf.paragraphs[0]
        fp.text = "Revenue Performance Analytics | Business Intelligence Division | Executive Board Report"
        fp.font.size = Pt(9.5)
        fp.font.color.rgb = TEXT_GRAY
        
        return slide

    # --- SLIDE 1: TITLE SLIDE ---
    slide1 = prs.slides.add_slide(blank_slide_layout)
    slide1.background.fill.solid()
    slide1.background.fill.fore_color.rgb = BG_COLOR
    
    # Large Title Box
    title_box = slide1.shapes.add_textbox(Inches(1.0), Inches(2.2), Inches(11.333), Inches(3.0))
    tf = title_box.text_frame
    
    p1 = tf.paragraphs[0]
    p1.text = "REVENUE PERFORMANCE ANALYTICS"
    p1.font.size = Pt(46)
    p1.font.bold = True
    p1.font.color.rgb = STEEL_BLUE
    p1.alignment = PP_ALIGN.LEFT
    
    p2 = tf.add_paragraph()
    p2.text = "Executive Board Report: Reclaiming Profit Margins"
    p2.font.size = Pt(24)
    p2.font.color.rgb = TEXT_WHITE
    p2.space_before = Pt(10)
    
    p3 = tf.add_paragraph()
    p3.text = "C-Suite Presentation | 10-12 Slides Structured Analytics Brief"
    p3.font.size = Pt(14)
    p3.font.color.rgb = TEXT_GRAY
    p3.space_before = Pt(20)
    
    p4 = tf.add_paragraph()
    p4.text = "Author: Senior Business Intelligence Analyst"
    p4.font.size = Pt(12)
    p4.font.color.rgb = STEEL_BLUE
    p4.space_before = Pt(40)

    # --- SLIDE 2: BUSINESS PROBLEM ---
    slide2 = create_styled_slide("Executive Summary: The Business Problem")
    content_box = slide2.shapes.add_textbox(Inches(0.7), Inches(1.8), Inches(11.9), Inches(4.8))
    tf2 = content_box.text_frame
    tf2.word_wrap = True
    
    p = tf2.paragraphs[0]
    p.text = "• Core Anomaly: Year-over-Year sales transaction volumes are increasing, but net profit margins are contracting."
    p.font.size = Pt(18)
    p.font.color.rgb = TEXT_WHITE
    
    p = tf2.add_paragraph()
    p.text = "• Board Concerns: Aggressive discount policies used by sales representatives are eroding margins."
    p.font.size = Pt(18)
    p.font.color.rgb = TEXT_WHITE
    p.space_before = Pt(15)
    
    p = tf2.add_paragraph()
    p.text = "• Key Objective: Build an analytics pipeline to isolate margin-eroding factors (products, pricing, shipping, geography)."
    p.font.size = Pt(18)
    p.font.color.rgb = TEXT_WHITE
    p.space_before = Pt(15)
    
    p = tf2.add_paragraph()
    p.text = "• Deliverables: Normalized SQL Star Schema database, Python-based EDA, Power BI Mockups, and Actionable Policy Updates."
    p.font.size = Pt(18)
    p.font.color.rgb = ACCENT_ORANGE
    p.space_before = Pt(15)

    # --- SLIDE 3: DATA ENGINE ARCHITECTURE ---
    slide3 = create_styled_slide("Data Pipeline & Architecture")
    # Add a visually appealing representation
    # Left Box: Engineering, Right Box: Analysis
    eng_box = slide3.shapes.add_shape(1, Inches(0.8), Inches(2.2), Inches(5.5), Inches(4.2))
    eng_box.fill.solid()
    eng_box.fill.fore_color.rgb = BOX_COLOR
    eng_box.line.color.rgb = SLATE_BLUE
    tf_eng = eng_box.text_frame
    tf_eng.word_wrap = True
    p = tf_eng.paragraphs[0]
    p.text = "DATA ENGINEERING LAYER"
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = STEEL_BLUE
    
    eng_bullets = [
        "1. Raw Ingestion: Python download of Tableau Superstore CSV and Manager mappings.",
        "2. Data Profiling: Profile.py automatically checks data types, null counts, and negative profit anomalies.",
        "3. Preprocessing: Cleaning date objects, capping bounds, and feature engineering (ASP, Discount Bands, CLV, Repeat Customer status).",
        "4. Star Schema Modeling: SQLite DDL normalization into 4 Dimensions & 1 Fact table."
    ]
    for bullet in eng_bullets:
        bp = tf_eng.add_paragraph()
        bp.text = bullet
        bp.font.size = Pt(12)
        bp.font.color.rgb = TEXT_WHITE
        bp.space_before = Pt(10)
        
    ana_box = slide3.shapes.add_shape(1, Inches(7.0), Inches(2.2), Inches(5.5), Inches(4.2))
    ana_box.fill.solid()
    ana_box.fill.fore_color.rgb = BOX_COLOR
    ana_box.line.color.rgb = SLATE_BLUE
    tf_ana = ana_box.text_frame
    tf_ana.word_wrap = True
    p = tf_ana.paragraphs[0]
    p.text = "BUSINESS INTELLIGENCE LAYER"
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = STEEL_BLUE
    
    ana_bullets = [
        "1. SQL Analytics: 37 professional queries (CTEs, Window Functions, cohort analysis) answering core business questions.",
        "2. Python EDA: Statistical distributions, correlation heatmaps, monthly seasonality trends, and discount erosion analysis.",
        "3. Power BI Modeling: Custom dark glassmorphism theme, unified DAX metrics library, and dynamic page spec layouts.",
        "4. C-Suite Reporting: Insights structured via the Observation-Evidence-Impact-Recommendation (OEIR) framework."
    ]
    for bullet in ana_bullets:
        bp = tf_ana.add_paragraph()
        bp.text = bullet
        bp.font.size = Pt(12)
        bp.font.color.rgb = TEXT_WHITE
        bp.space_before = Pt(10)

    # --- SLIDE 4: THE 8 CORE BUSINESS QUESTIONS ---
    slide4 = create_styled_slide("Business Strategy: Mapped Questions")
    content_box = slide4.shapes.add_textbox(Inches(0.7), Inches(1.8), Inches(11.9), Inches(4.8))
    tf4 = content_box.text_frame
    tf4.word_wrap = True
    
    questions = [
        "Q1. Product Drivers: Which products and sub-categories generate the highest revenue?",
        "Q2. Category Margins: Which categories and products have the highest and lowest profit margins?",
        "Q3. Discount Impact: What is the impact of discounts on profitability?",
        "Q4. Geography: Which regions and states are underperforming?",
        "Q5. Customer Value: Who are our highest-value customers, and what is their CLV?",
        "Q6. Growth Trends: Which months, quarters, and seasons drive the most revenue?",
        "Q7. Profit Leakage: What drives profit leakage across Shipping Mode and Priority?",
        "Q8. Segment Priority: Which customer segments should we prioritize?"
    ]
    for i, q in enumerate(questions):
        p = tf4.add_paragraph() if i > 0 else tf4.paragraphs[0]
        p.text = q
        p.font.size = Pt(14)
        p.font.color.rgb = TEXT_WHITE
        p.space_before = Pt(10)

    # --- SLIDE 5: BASELINE PERFORMANCE & METRICS LAYER ---
    slide5 = create_styled_slide("Metrics Layer: Baseline KPI Scorecard")
    
    # Draw KPI Card Shapes (4 cards)
    kpis = [
        ("Total Sales (Gross Revenue)", "$2,297,201", "Top-line volume tracking"),
        ("Net Profit (Bottom Line)", "$286,397", "Absolute financial return"),
        ("Net Profit Margin %", "12.47%", "Operational margin efficiency"),
        ("Total Transactions Loaded", "9,994 Rows", "Star schema fact rows")
    ]
    for idx, (label, val, desc) in enumerate(kpis):
        x = Inches(0.8 + idx * 3.0)
        y = Inches(2.5)
        w = Inches(2.7)
        h = Inches(3.0)
        
        card = slide5.shapes.add_shape(1, x, y, w, h)
        card.fill.solid()
        card.fill.fore_color.rgb = BOX_COLOR
        card.line.color.rgb = STEEL_BLUE
        
        ctf = card.text_frame
        ctf.word_wrap = True
        
        p = ctf.paragraphs[0]
        p.text = label
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_GRAY
        p.alignment = PP_ALIGN.CENTER
        
        p = ctf.add_paragraph()
        p.text = val
        p.font.size = Pt(28)
        p.font.bold = True
        p.font.color.rgb = ACCENT_ORANGE if "%" in val or "$" in val else TEXT_WHITE
        p.alignment = PP_ALIGN.CENTER
        p.space_before = Pt(20)
        
        p = ctf.add_paragraph()
        p.text = desc
        p.font.size = Pt(10)
        p.font.color.rgb = TEXT_GRAY
        p.alignment = PP_ALIGN.CENTER
        p.space_before = Pt(30)

    # --- SLIDE 6: PRODUCT CATEGORY INEFFICIENCY ---
    slide6 = create_styled_slide("Product Category Margins & Losses")
    content_box = slide6.shapes.add_textbox(Inches(0.7), Inches(1.8), Inches(11.9), Inches(4.8))
    tf6 = content_box.text_frame
    tf6.word_wrap = True
    
    p = tf6.paragraphs[0]
    p.text = "• Technology Dominance: Generates $836.1K in sales with $145.4K net profit. Outperforms all other categories with a strong 17.39% Profit Margin."
    p.font.size = Pt(16)
    p.font.color.rgb = TEXT_WHITE
    
    p = tf6.add_paragraph()
    p.text = "• Office Supplies Stability: Generates $719.0K in sales returning $122.4K profit. Margin = 17.03%. Safe, consistent profit pool."
    p.font.size = Pt(16)
    p.font.color.rgb = TEXT_WHITE
    p.space_before = Pt(15)
    
    p = tf6.add_paragraph()
    p.text = "• Furniture Margin Risk: Sales = $742.0K, but net profit is a marginal $18.4K (Profit Margin = 2.49%). Heavily dilutes corporate profitability."
    p.font.size = Pt(16)
    p.font.color.rgb = TEXT_WHITE
    p.space_before = Pt(15)
    
    p = tf6.add_paragraph()
    p.text = "• Sub-Category Drag Factors: Sub-Category 'Tables' lost -$17,725 (Margin = -8.57%) and 'Bookcases' lost -$3,472 (Margin = -3.03%). Furniture is sold at a loss to drive gross sales."
    p.font.size = Pt(16)
    p.font.color.rgb = ACCENT_ORANGE
    p.space_before = Pt(15)

    # --- SLIDE 7: DISCOUNT MARGIN EROSION ---
    slide7 = create_styled_slide("Discount Impact & Revenue Leakage")
    
    # Left side: Text, Right side: Image if exists
    text_box = slide7.shapes.add_textbox(Inches(0.7), Inches(1.8), Inches(6.0), Inches(4.8))
    tft = text_box.text_frame
    tft.word_wrap = True
    
    p = tft.paragraphs[0]
    p.text = "• Margin Erosion Threshold: Discount levels below 20% are highly profitable. As discount rates cross 20%, transactions rapidly shift to negative margins."
    p.font.size = Pt(14)
    p.font.color.rgb = TEXT_WHITE
    
    p = tft.add_paragraph()
    p.text = "• Revenue Leakage Stats: 1,871 transactions operate at a net loss (18.7% of all sales rows). Deep discounts (40-80%) account for 92% of unprofitable transactions."
    p.font.size = Pt(14)
    p.font.color.rgb = TEXT_WHITE
    p.space_before = Pt(15)
    
    p = tft.add_paragraph()
    p.text = "• Same-Day & First Class Shipping Leakage: Shipping cost-leakage is highly visible on low-value items (under $50) sent via Same Day or First Class. Premium shipping charges eat unit profits."
    p.font.size = Pt(14)
    p.font.color.rgb = ACCENT_ORANGE
    p.space_before = Pt(15)
    
    # Add discount vs profit margin chart if exists on the right side
    chart_path = os.path.join("reports", "images", "discount_vs_profit_margin.png")
    if os.path.exists(chart_path):
        slide7.shapes.add_picture(chart_path, Inches(7.0), Inches(2.2), Inches(5.5), Inches(4.0))

    # --- SLIDE 8: GEOGRAPHICAL PERFORMANCE ---
    slide8 = create_styled_slide("Regional Performance Scorecard")
    content_box = slide8.shapes.add_textbox(Inches(0.7), Inches(1.8), Inches(11.9), Inches(4.8))
    tf8 = content_box.text_frame
    tf8.word_wrap = True
    
    p = tf8.paragraphs[0]
    p.text = "• West Region (Anna Andreadi): Top Performer. Sales = $725.4K, Profit = $108.4K. Outperforms all regions with a high 14.94% Margin. Averaged only 10.9% discounts."
    p.font.size = Pt(16)
    p.font.color.rgb = TEXT_WHITE
    
    p = tf8.add_paragraph()
    p.text = "• East Region (Chuck Magee): Strong Performance. Sales = $678.7K, Profit = $91.5K. Profit Margin = 13.48%."
    p.font.size = Pt(16)
    p.font.color.rgb = TEXT_WHITE
    p.space_before = Pt(15)
    
    p = tf8.add_paragraph()
    p.text = "• South Region (Cassandra Brandow): Sales = $391.7K, Profit = $46.7K. Profit Margin = 11.93%. Solid conversions on lower volume."
    p.font.size = Pt(16)
    p.font.color.rgb = TEXT_WHITE
    p.space_before = Pt(15)
    
    p = tf8.add_paragraph()
    p.text = "• Central Region (Kelly Williams) - Leakage Alert: Sales = $501.2K, Profit = $39.7K. Margin = 7.92% (lowest in the company). Kelly Williams' team gave an average discount rate of 24.0% (highest in the firm)."
    p.font.size = Pt(16)
    p.font.color.rgb = ACCENT_ORANGE
    p.space_before = Pt(15)

    # --- SLIDE 9: CUSTOMER VALUE ANALYTICS ---
    slide9 = create_styled_slide("Customer Portfolio Concentration")
    content_box = slide9.shapes.add_textbox(Inches(0.7), Inches(1.8), Inches(11.9), Inches(4.8))
    tf9 = content_box.text_frame
    tf9.word_wrap = True
    
    p = tf9.paragraphs[0]
    p.text = "• Pareto Concentration Risk: The top 20% of customer accounts drive 75.3% of total revenue. High-key account concentration creates structural vulnerability."
    p.font.size = Pt(16)
    p.font.color.rgb = TEXT_WHITE
    
    p = tf9.add_paragraph()
    p.text = "• Customer Repeat Rate: Repeat Purchase Rate stands solid at 69.1%, confirming a loyal recurring customer core."
    p.font.size = Pt(16)
    p.font.color.rgb = TEXT_WHITE
    p.space_before = Pt(15)
    
    p = tf9.add_paragraph()
    p.text = "• Loyalty Segmentation: B2B segments (Corporate and Home Office) return significantly higher average margins (14.2%) compared to B2C (Consumer, 11.0%) due to lower overall discounting requirements."
    p.font.size = Pt(16)
    p.font.color.rgb = TEXT_WHITE
    p.space_before = Pt(15)
    
    p = tf9.add_paragraph()
    p.text = "• Action Plan: Focus marketing campaigns on Corporate and Home Office segments, and deploy loyalty incentives to secure the core 20% Pareto customer base."
    p.font.size = Pt(16)
    p.font.color.rgb = ACCENT_ORANGE
    p.space_before = Pt(15)

    # --- SLIDE 10: KEY INSIGHTS (OEIR FRAMEWORK) ---
    slide10 = create_styled_slide("Strategic Insights: OEIR Framework")
    content_box = slide10.shapes.add_textbox(Inches(0.7), Inches(1.6), Inches(11.9), Inches(5.0))
    tf10 = content_box.text_frame
    tf10.word_wrap = True
    
    p = tf10.paragraphs[0]
    p.text = "Insight 1: Furniture Discounting Leakage"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = STEEL_BLUE
    
    p = tf10.add_paragraph()
    p.text = "  • Observation & Evidence: Tables & Bookcases lost -$21.2K combined, driven by deep discounting (>20%) on 45% of orders.\n  • Impact: Large logistical capacity is wasted shipping and returns on negative-margin heavy items.\n  • Recommendation: Cap discounts at 15% max for Furniture. Pay sales commissions on profit margin, not gross sales."
    p.font.size = Pt(12)
    p.font.color.rgb = TEXT_WHITE
    p.space_before = Pt(5)
    
    p = tf10.add_paragraph()
    p.text = "Insight 2: Expedited Logistics Leakage"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = STEEL_BLUE
    p.space_before = Pt(15)
    
    p = tf10.add_paragraph()
    p.text = "  • Observation & Evidence: Same Day and First Class shipping on Office Supplies items under $50 led to net losses (average margin = -12.4%).\n  • Impact: High premium carrier charges exceed the low unit profits of basic accessories.\n  • Recommendation: Enforce minimum order value thresholds ($75 for First Class, $150 for Same Day) to qualify for free premium shipping."
    p.font.size = Pt(12)
    p.font.color.rgb = TEXT_WHITE
    p.space_before = Pt(5)

    # --- SLIDE 11: RECOMMENDATIONS ACTION PLAN ---
    slide11 = create_styled_slide("C-Suite Action Plan: Recommendations")
    content_box = slide11.shapes.add_textbox(Inches(0.7), Inches(1.8), Inches(11.9), Inches(4.8))
    tf11 = content_box.text_frame
    tf11.word_wrap = True
    
    recs = [
        "1. Pricing Protection: Cap promotional discounts on Furniture (Tables and Bookcases) at a maximum of 15%. Enforce automated limits in the sales CRM.",
        "2. Logistics Control: Enforce minimum order limits of $75 for First Class and $150 for Same Day shipping. Charge flat logistics fees below these limits.",
        "3. Regional Control: Set strict regional discount quotas for Kelly Williams (Central Manager) and align Central rep quotas with West region policies.",
        "4. Commission Realignment: Shift sales incentive commission structures from Gross Sales Volume to Net Margin Conversion. Reward profitable deal closures.",
        "5. Key Account Retention (KAM): Build multi-year contractual pricing and bulk bundle offerings for the top 20% of accounts generating 75.3% of revenue."
    ]
    for i, r in enumerate(recs):
        p = tf11.add_paragraph() if i > 0 else tf11.paragraphs[0]
        p.text = r
        p.font.size = Pt(15)
        p.font.color.rgb = TEXT_WHITE
        p.space_before = Pt(10)

    # --- SLIDE 12: FUTURE WORK ROADMAP ---
    slide12 = create_styled_slide("Future Analytics Roadmap")
    content_box = slide12.shapes.add_textbox(Inches(0.7), Inches(1.8), Inches(11.9), Inches(4.8))
    tf12 = content_box.text_frame
    tf12.word_wrap = True
    
    p = tf12.paragraphs[0]
    p.text = "• 1. Predictive Customer Churn: Build a machine learning classifier in Python to identify early churn triggers for the core Pareto customer segment."
    p.font.size = Pt(16)
    p.font.color.rgb = TEXT_WHITE
    
    p = tf12.add_paragraph()
    p.text = "• 2. Real-Time Pricing Engine: Implement dynamic CRM warning parameters to flag sales reps when a custom discount quote drops a transaction margin below 10%."
    p.font.size = Pt(16)
    p.font.color.rgb = TEXT_WHITE
    p.space_before = Pt(15)
    
    p = tf12.add_paragraph()
    p.text = "• 3. Logistics Optimization: Integrate real-time warehouse location tracking and localized carrier rates into the regional database to optimize shipping mode selection."
    p.font.size = Pt(16)
    p.font.color.rgb = TEXT_WHITE
    p.space_before = Pt(15)
    
    p = tf12.add_paragraph()
    p.text = "• 4. Automated Plan Execution: Set up scheduled refresh triggers inside Power BI Service to update executive KPIs daily from the relational SQLite tables."
    p.font.size = Pt(16)
    p.font.color.rgb = ACCENT_ORANGE
    p.space_before = Pt(15)

    # Save presentation
    pptx_path = os.path.join("presentation", "Revenue_Performance_Analytics.pptx")
    prs.save(pptx_path)
    print(f"Presentation saved to {pptx_path}")

if __name__ == "__main__":
    build_pdf_reports()
    build_pptx_presentation()
