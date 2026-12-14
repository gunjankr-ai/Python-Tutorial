import geopandas as gpd
import matplotlib.pyplot as plt

# 1. Shapefile load karein
india = gpd.read_file("Admin2.shx")
bihar = india[india['STATE'] == 'Bihar']
buxar = bihar[bihar['DISTRICT'] == 'Buxar']

# 2. 3 Subplots create karein
fig = plt.figure(figsize=(12, 8))
ax1 = plt.subplot2grid((2, 2), (0, 0)) # India
ax2 = plt.subplot2grid((2, 2), (0, 1)) # Bihar
ax3 = plt.subplot2grid((2, 2), (1, 0), colspan=2) # Buxar + Gokul Jalashay

# 3. Plots plot karein aur Gokul Jalashay ko red point/polygon se show karein
# 4. plt.savefig("Figure1_Study_Area.png", dpi=300)