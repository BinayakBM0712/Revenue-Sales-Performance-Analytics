import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

def draw_er_diagram():
    fig, ax = plt.subplots(figsize=(14, 10))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 10)
    ax.axis('off')
    
    # Corporate Color Palette
    primary_color = '#1f4e79'  # Steel Blue
    dim_color = '#2f5597'      # Slate Blue
    bg_color = '#f2f2f2'       # Light Gray
    border_color = '#404040'   # Dark Gray
    line_color = '#7f7f7f'     # Muted Gray
    
    # helper to draw tables
    def draw_table(x, y, w, h, name, fields, pk_idx=0, fk_indices=[]):
        # Header
        rect_hdr = patches.Rectangle((x, y + h - 0.6), w, 0.6, linewidth=1, edgecolor=border_color, facecolor=primary_color)
        ax.add_patch(rect_hdr)
        ax.text(x + w/2, y + h - 0.3, name, color='white', weight='bold', ha='center', va='center', fontsize=11)
        
        # Body
        rect_body = patches.Rectangle((x, y), w, h - 0.6, linewidth=1, edgecolor=border_color, facecolor=bg_color)
        ax.add_patch(rect_body)
        
        # Fields
        for i, field in enumerate(fields):
            y_pos = y + h - 0.6 - 0.3 * (i + 1)
            
            # Highlight keys
            prefix = ""
            weight = 'normal'
            if i == pk_idx and pk_idx is not None:
                prefix = "PK | "
                weight = 'bold'
            elif i in fk_indices:
                prefix = "FK | "
                weight = 'bold'
                
            ax.text(x + 0.2, y_pos + 0.08, f"{prefix}{field}", color='#262626', va='center', ha='left', fontsize=9.5, weight=weight)

    # 1. Fact_Orders (Center)
    fact_fields = [
        "Order_Line_ID (INTEGER)", "Order_ID (VARCHAR)", "Order_Date_Key (INTEGER)",
        "Customer_Key (INTEGER)", "Product_Key (INTEGER)", "Region_Key (INTEGER)",
        "Sales (DECIMAL)", "Quantity (INTEGER)", "Discount (DECIMAL)", "Profit (DECIMAL)",
        "Shipping_Mode (VARCHAR)", "Order_Priority (VARCHAR)"
    ]
    draw_table(5.0, 3.0, 4.0, 4.5, "Fact_Orders", fact_fields, pk_idx=0, fk_indices=[2, 3, 4, 5])
    
    # 2. Dim_Customers (Top Left)
    cust_fields = ["Customer_Key (INTEGER)", "Customer_ID (VARCHAR)", "Customer_Name (VARCHAR)", "Segment (VARCHAR)"]
    draw_table(0.5, 6.5, 3.2, 2.2, "Dim_Customers", cust_fields, pk_idx=0)
    
    # 3. Dim_Products (Top Right)
    prod_fields = ["Product_Key (INTEGER)", "Product_ID (VARCHAR)", "Product_Name (VARCHAR)", "Category (VARCHAR)", "Sub_Category (VARCHAR)"]
    draw_table(10.3, 6.5, 3.2, 2.5, "Dim_Products", prod_fields, pk_idx=0)
    
    # 4. Dim_Calendar (Bottom Left)
    cal_fields = ["Calendar_Key (INTEGER)", "Date (DATE)", "Day (INT)", "Month (INT)", "Month_Name (VAR)", "Quarter (INT)", "Year (INT)"]
    draw_table(0.5, 1.0, 3.2, 3.0, "Dim_Calendar", cal_fields, pk_idx=0)
    
    # 5. Dim_Regions (Bottom Right)
    reg_fields = ["Region_Key (INTEGER)", "City (VARCHAR)", "State (VARCHAR)", "Region (VARCHAR)", "Regional_Manager (VARCHAR)"]
    draw_table(10.3, 1.0, 3.2, 2.5, "Dim_Regions", reg_fields, pk_idx=0)
    
    # Connections (Arrows & Lines)
    # Customers to Fact (Key to Key)
    # Cust PK: (3.7, 8.1) -> Fact FK: (5.0, 6.0)
    ax.annotate('', xy=(5.0, 6.0), xytext=(3.7, 8.1),
                arrowprops=dict(arrowstyle="->", color=line_color, lw=1.5, connectionstyle="angle,angleA=0,angleB=90,rad=10"))
    ax.text(3.9, 8.2, "1", fontsize=9, color=line_color, weight='bold')
    ax.text(4.8, 6.2, "N", fontsize=9, color=line_color, weight='bold')
    
    # Products to Fact
    # Prod PK: (10.3, 8.1) -> Fact FK: (9.0, 5.6)
    ax.annotate('', xy=(9.0, 5.6), xytext=(10.3, 8.1),
                arrowprops=dict(arrowstyle="->", color=line_color, lw=1.5, connectionstyle="angle,angleA=0,angleB=-90,rad=10"))
    ax.text(10.1, 8.2, "1", fontsize=9, color=line_color, weight='bold')
    ax.text(9.2, 5.8, "N", fontsize=9, color=line_color, weight='bold')
    
    # Calendar to Fact
    # Cal PK: (3.7, 3.4) -> Fact FK: (5.0, 4.4)
    ax.annotate('', xy=(5.0, 4.4), xytext=(3.7, 3.4),
                arrowprops=dict(arrowstyle="->", color=line_color, lw=1.5, connectionstyle="angle,angleA=0,angleB=90,rad=10"))
    ax.text(3.9, 3.5, "1", fontsize=9, color=line_color, weight='bold')
    ax.text(4.8, 4.0, "N", fontsize=9, color=line_color, weight='bold')
    
    # Regions to Fact
    # Reg PK: (10.3, 2.9) -> Fact FK: (9.0, 4.0)
    ax.annotate('', xy=(9.0, 4.0), xytext=(10.3, 2.9),
                arrowprops=dict(arrowstyle="->", color=line_color, lw=1.5, connectionstyle="angle,angleA=0,angleB=-90,rad=10"))
    ax.text(10.1, 2.6, "1", fontsize=9, color=line_color, weight='bold')
    ax.text(9.2, 3.7, "N", fontsize=9, color=line_color, weight='bold')
    
    plt.title("Revenue Performance Analytics - Star Schema ER Diagram", fontsize=14, weight='bold', color=primary_color, pad=20)
    
    os.makedirs("docs", exist_ok=True)
    er_path = os.path.join("docs", "ER_Diagram.png")
    plt.savefig(er_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"ER Diagram saved to {er_path}")

def draw_pipeline_diagram():
    fig, ax = plt.subplots(figsize=(12, 3))
    ax.set_xlim(0, 18)
    ax.set_ylim(0, 4)
    ax.axis('off')
    
    steps = [
        "CSV Files\n(Raw Data)", 
        "Python\nCleaning", 
        "SQLite\nDatabase", 
        "SQL\nAnalysis", 
        "Python\nEDA", 
        "Power BI\nDashboard", 
        "Executive\nReport"
    ]
    
    box_color = '#1f4e79'
    text_color = 'white'
    arrow_color = '#7f7f7f'
    
    for i, step in enumerate(steps):
        x = 0.5 + i * 2.5
        y = 1.2
        w = 1.8
        h = 1.6
        
        # draw step box (using standard Rectangle, avoiding boxstyle)
        rect = patches.Rectangle((x, y), w, h, linewidth=1.5, edgecolor='#404040', facecolor=box_color)
        ax.add_patch(rect)
        ax.text(x + w/2, y + h/2, step, color=text_color, weight='bold', ha='center', va='center', fontsize=9.5)
        
        # draw arrow to next box
        if i < len(steps) - 1:
            ax.annotate('', xy=(x + w + 0.6, y + h/2), xytext=(x + w + 0.1, y + h/2),
                        arrowprops=dict(arrowstyle="->", color=arrow_color, lw=2.5))
            
    plt.title("End-to-End Business Intelligence Data Pipeline", fontsize=13, weight='bold', color='#1f4e79', pad=15)
    
    os.makedirs("docs", exist_ok=True)
    pipe_path = os.path.join("docs", "Pipeline_Diagram.png")
    plt.savefig(pipe_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Pipeline Diagram saved to {pipe_path}")

def write_drawio_file():
    drawio_content = """<mxfile host="Electron" modified="2026-06-26T07:34:00.000Z" agent="Antigravity Agent" version="20.0.0" type="device">
  <diagram id="ER-Star-Schema" name="Superstore Star Schema">
    <mxGraphModel dx="1200" dy="900" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="827" pageHeight="1169" math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />
        
        <!-- Fact_Orders Table Box -->
        <mxCell id="fact_orders" value="&lt;b&gt;Fact_Orders&lt;/b&gt;&lt;hr/&gt;🔑 Order_Line_ID (INT)&lt;br/&gt;🔗 Order_Date_Key (INT)&lt;br/&gt;🔗 Customer_Key (INT)&lt;br/&gt;🔗 Product_Key (INT)&lt;br/&gt;🔗 Region_Key (INT)&lt;br/&gt;Order_ID (VARCHAR)&lt;br/&gt;Sales (DECIMAL)&lt;br/&gt;Quantity (INT)&lt;br/&gt;Discount (DECIMAL)&lt;br/&gt;Profit (DECIMAL)&lt;br/&gt;Shipping_Mode (VARCHAR)&lt;br/&gt;Order_Priority (VARCHAR)" style="shape=swimlane;fontStyle=0;childLayout=sheetLayout;horizontal=1;startSize=26;horizontalStack=0;resizeParent=1;resizeParentMax=0;resizeLast=0;collapsible=1;marginBottom=0;html=1;align=center;fillColor=#1F4E79;fontColor=#ffffff;strokeColor=#404040;" parent="1" vertex="1">
          <mxGeometry x="300" y="240" width="220" height="250" as="geometry" />
        </mxCell>
        
        <!-- Dim_Customers Table Box -->
        <mxCell id="dim_customers" value="&lt;b&gt;Dim_Customers&lt;/b&gt;&lt;hr/&gt;🔑 Customer_Key (INT)&lt;br/&gt;Customer_ID (VARCHAR)&lt;br/&gt;Customer_Name (VARCHAR)&lt;br/&gt;Segment (VARCHAR)" style="shape=swimlane;fontStyle=0;childLayout=sheetLayout;horizontal=1;startSize=26;horizontalStack=0;resizeParent=1;resizeParentMax=0;resizeLast=0;collapsible=1;marginBottom=0;html=1;align=center;fillColor=#2F5597;fontColor=#ffffff;strokeColor=#404040;" parent="1" vertex="1">
          <mxGeometry x="40" y="40" width="200" height="120" as="geometry" />
        </mxCell>
        
        <!-- Dim_Products Table Box -->
        <mxCell id="dim_products" value="&lt;b&gt;Dim_Products&lt;/b&gt;&lt;hr/&gt;🔑 Product_Key (INT)&lt;br/&gt;Product_ID (VARCHAR)&lt;br/&gt;Product_Name (VARCHAR)&lt;br/&gt;Category (VARCHAR)&lt;br/&gt;Sub_Category (VARCHAR)" style="shape=swimlane;fontStyle=0;childLayout=sheetLayout;horizontal=1;startSize=26;horizontalStack=0;resizeParent=1;resizeParentMax=0;resizeLast=0;collapsible=1;marginBottom=0;html=1;align=center;fillColor=#2F5597;fontColor=#ffffff;strokeColor=#404040;" parent="1" vertex="1">
          <mxGeometry x="580" y="40" width="200" height="140" as="geometry" />
        </mxCell>
        
        <!-- Dim_Calendar Table Box -->
        <mxCell id="dim_calendar" value="&lt;b&gt;Dim_Calendar&lt;/b&gt;&lt;hr/&gt;🔑 Calendar_Key (INT)&lt;br/&gt;Date (DATE)&lt;br/&gt;Day (INT)&lt;br/&gt;Month (INT)&lt;br/&gt;Month_Name (VARCHAR)&lt;br/&gt;Quarter (INT)&lt;br/&gt;Year (INT)" style="shape=swimlane;fontStyle=0;childLayout=sheetLayout;horizontal=1;startSize=26;horizontalStack=0;resizeParent=1;resizeParentMax=0;resizeLast=0;collapsible=1;marginBottom=0;html=1;align=center;fillColor=#2F5597;fontColor=#ffffff;strokeColor=#404040;" parent="1" vertex="1">
          <mxGeometry x="40" y="320" width="200" height="170" as="geometry" />
        </mxCell>
        
        <!-- Dim_Regions Table Box -->
        <mxCell id="dim_regions" value="&lt;b&gt;Dim_Regions&lt;/b&gt;&lt;hr/&gt;🔑 Region_Key (INT)&lt;br/&gt;City (VARCHAR)&lt;br/&gt;State (VARCHAR)&lt;br/&gt;Region (VARCHAR)&lt;br/&gt;Regional_Manager (VARCHAR)" style="shape=swimlane;fontStyle=0;childLayout=sheetLayout;horizontal=1;startSize=26;horizontalStack=0;resizeParent=1;resizeParentMax=0;resizeLast=0;collapsible=1;marginBottom=0;html=1;align=center;fillColor=#2F5597;fontColor=#ffffff;strokeColor=#404040;" parent="1" vertex="1">
          <mxGeometry x="580" y="320" width="200" height="140" as="geometry" />
        </mxCell>
        
        <!-- Customer Connector -->
        <mxCell id="conn_customer" value="" style="edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;exitX=1;exitY=0.5;exitDx=0;exitDy=0;entryX=0;entryY=0.25;entryDx=0;entryDy=0;strokeWidth=1.5;strokeColor=#7F7F7F;" parent="1" source="dim_customers" target="fact_orders" edge="1">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        
        <!-- Product Connector -->
        <mxCell id="conn_product" value="" style="edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;exitX=0;exitY=0.5;exitDx=0;exitDy=0;entryX=1;entryY=0.25;entryDx=0;entryDy=0;strokeWidth=1.5;strokeColor=#7F7F7F;" parent="1" source="dim_products" target="fact_orders" edge="1">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        
        <!-- Calendar Connector -->
        <mxCell id="conn_calendar" value="" style="edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;exitX=1;exitY=0.5;exitDx=0;exitDy=0;entryX=0;entryY=0.75;entryDx=0;entryDy=0;strokeWidth=1.5;strokeColor=#7F7F7F;" parent="1" source="dim_calendar" target="fact_orders" edge="1">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
        
        <!-- Region Connector -->
        <mxCell id="conn_region" value="" style="edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;exitX=0;exitY=0.5;exitDx=0;exitDy=0;entryX=1;entryY=0.75;entryDx=0;entryDy=0;strokeWidth=1.5;strokeColor=#7F7F7F;" parent="1" source="dim_regions" target="fact_orders" edge="1">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
"""
    os.makedirs("docs", exist_ok=True)
    drawio_path = os.path.join("docs", "ER_Diagram.drawio")
    with open(drawio_path, 'w', encoding='utf-8') as f:
        f.write(drawio_content.strip())
    print(f"Draw.io XML saved to {drawio_path}")

if __name__ == "__main__":
    draw_er_diagram()
    draw_pipeline_diagram()
    write_drawio_file()
