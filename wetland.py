import matplotlib.pyplot as plt
import matplotlib.patches as patches

fig, ax = plt.subplots(figsize=(14, 16), dpi=300)
ax.set_xlim(0, 100)
ax.set_ylim(0, 110)
ax.axis('off')

# Color palette for professional research paper
colors = {
    "P1": "#E1F5FE",  # Blue
    "P2": "#E8F5E9",  # Green
    "P3": "#FFF3E0",  # Orange
    "P4": "#F3E5F5",  # Purple
    "P5": "#FFEBEE",  # Red
    "P6": "#E0F2F1"   # Teal
}
borders = {
    "P1": "#0288D1",
    "P2": "#388E3C",
    "P3": "#F57C00",
    "P4": "#7B1FA2",
    "P5": "#D32F2F",
    "P6": "#00796B"
}

def draw_box(ax, x, y, w, h, title, text, bg, border):
    # Main Box
    box = patches.FancyBboxPatch((x, y), w, h,
                                 boxstyle="round,pad=0.5,rounding_size=1.2",
                                 facecolor=bg, edgecolor=border, linewidth=2)
    ax.add_patch(box)
    # Header Accent line
    ax.text(x + w/2, y + h - 2.2, title, ha='center', va='center',
            fontsize=12, fontweight='bold', color=border)
    # Body Text
    ax.text(x + w/2, y + (h - 2.5)/2, text, ha='center', va='center',
            fontsize=9.5, color='#212121', multialignment='center', linespacing=1.3)

def draw_arrow(ax, x1, y1, x2, y2):
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(facecolor='#424242', edgecolor='#424242',
                                width=2, headwidth=8, headlength=8, shrink=0.08))

# Title
ax.text(50, 106, "End-to-End Machine Learning & Remote Sensing Pipeline",
        ha='center', va='center', fontsize=16, fontweight='bold', color='#1A237E')
ax.text(50, 103, "Study Area: Gokul Jalashay Ramsar Site, Bihar",
        ha='center', va='center', fontsize=12, fontstyle='italic', color='#555555')

# 1. Phase 1
draw_box(ax, 10, 88, 80, 11,
         "PHASE 1: MULTI-TEMPORAL DATA INGESTION & FILTERING",
         "• 99 High-Resolution Satellite Scenes of Gokul Jalashay Corridor\n"
         "• Automated HSV Color Masking to Suppress Yellow Road Lines & Text Annotations",
         colors["P1"], borders["P1"])

# 2. Phase 2
draw_box(ax, 10, 71, 80, 12,
         "PHASE 2: SPECTRAL & SPATIAL FEATURE ENGINEERING",
         "• Normalized Visible Spectrum: r, g, b ∈ [0, 1]\n"
         "• HSV Color Space: Hue (h), Saturation (s), Value (v)\n"
         "• Vegetation & Albedo Indices: NGRDI = (g - r)/(g + r + ε) | Brightness = (r + g + b)/3\n"
         "• 7-Dimensional Vector Construction: X(x, y) = [r, g, b, h, s, v, NGRDI, Brightness]",
         colors["P2"], borders["P2"])

# 3. Phase 3
draw_box(ax, 10, 54, 80, 12,
         "PHASE 3: DETERMINISTIC RULE-BASED CALIBRATION HARVESTING",
         "• Class 0 (Water): Low V / Dominant Blue Channel\n"
         "• Class 1 (Vegetation): Dominant Green Channel (NGRDI > 0)\n"
         "• Class 2 (Bare Soil / Sand): High Radiance & Symmetrical Albedo\n"
         "• Pure Dataset Generation: 58,971 Feature Vectors (Zero Label Inversion)",
         colors["P3"], borders["P3"])

# 4. Phase 4
draw_box(ax, 10, 37, 80, 12,
         "PHASE 4: ENSEMBLE CLASSIFIER OPTIMIZATION",
         "• Stratified Dataset Splitting: 80% Training (47,176 pts) | 20% Holdout Test (11,795 pts)\n"
         "• Random Forest Architecture: 120 Estimators, Max Depth = 20, Parallelized Execution\n"
         "• Model Serialization: Exported to 'universal_wetland_model_99acc.pkl'",
         colors["P4"], borders["P4"])

# 5. Phase 5
draw_box(ax, 10, 20, 80, 12,
         "PHASE 5: STATISTICAL EVALUATION & DECOUPLING VERIFICATION",
         "• Overall Accuracy: 91.57% | Macro F1-Score: 91.52%\n"
         "• Class Breakdown: Soil/Sand (F1: 97.79%) | Water (Recall: 92.54%) | Vegetation (F1: 86.93%)\n"
         "• Robust Decoupling: Exactly 0 Misclassified Instances Between Water and Bare Soil",
         colors["P5"], borders["P5"])

# 6. Phase 6
draw_box(ax, 10, 3, 80, 12,
         "PHASE 6: ECOLOGICAL APPLICATION & DECISION SUPPORT",
         "• Automated Surface Area Quantification & Seasonal Water Contraction Tracking\n"
         "• Littoral Zone Margin Mapping for Migratory Waterfowl (Central Asian Flyway)\n"
         "• Open-Source Educational Machine Learning Framework for Regional Ramsar Governance",
         colors["P6"], borders["P6"])

# Connecting Arrows
draw_arrow(ax, 50, 88, 50, 83)
draw_arrow(ax, 50, 71, 50, 66)
draw_arrow(ax, 50, 54, 50, 49)
draw_arrow(ax, 50, 37, 50, 32)
draw_arrow(ax, 50, 20, 50, 15)

plt.tight_layout()
# Save high-resolution image for research paper
plt.savefig("wetland_workflow_diagram.png", dpi=300, bbox_inches='tight')
print("[SUCCESS] High-resolution diagram saved as 'wetland_workflow_diagram.png'")
plt.show()