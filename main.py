import pandas as pd
import geopandas
import matplotlib.pyplot as plt
from shapely.geometry import Point
import contextily as ctx

# Synthetic Data: Regions, Cases, Super-spreader events
data = {
    'Region': ['A', 'B', 'C', 'D', 'E'],
    'Latitude': [34.0522, 40.7128, 51.5074, -33.8688, 48.8566],
    'Longitude': [-118.2437, -74.0060, 0.1278, 151.2093, 2.3522],
    'Initial_Cases': [10, 5, 2, 8, 3],
    'Cases_After_1_Week': [25, 12, 5, 18, 7],
    'Super_Spreader_Event': [True, False, False, True, False]
}

df = pd.DataFrame(data)

# Create GeoDataFrame
geometry = [Point(xy) for xy in zip(df['Longitude'], df['Latitude'])]
gdf = geopandas.GeoDataFrame(df, geometry=geometry, crs="EPSG:4326")

# Calculate Case Increase
gdf['Case_Increase'] = gdf['Cases_After_1_Week'] - gdf['Initial_Cases']

# Visualize the data
fig, ax = plt.subplots(figsize=(12, 8))

# Plot regions
gdf.plot(ax=ax, color='lightgray', alpha=0.5)

# Plot super-spreader events in red
super_spreader_gdf = gdf[gdf['Super_Spreader_Event'] == True]
super_spreader_gdf.plot(ax=ax, color='red', markersize=gdf['Case_Increase'] * 10, label='Super-Spreader Event')

# Plot other regions in blue
non_super_spreader_gdf = gdf[gdf['Super_Spreader_Event'] == False]
non_super_spreader_gdf.plot(ax=ax, color='blue', markersize=gdf['Case_Increase'] * 10, label='Normal Spread')

# Add labels
for x, y, label in zip(gdf.geometry.x, gdf.geometry.y, gdf['Region']):
    ax.text(x, y, label, fontsize=12)

# Add a basemap
ctx.add_basemap(ax, crs=gdf.crs, source=ctx.providers.CartoDB.Voyager)

# Add title and legend
plt.title('Disease Spread and Super-Spreader Events', fontsize=16)
plt.xlabel('Longitude')
plt.ylabel('Latitude')
plt.legend()

# Show the plot
plt.show()

# Analyze the impact (simple example)
average_increase_super_spreader = gdf[gdf['Super_Spreader_Event'] == True]['Case_Increase'].mean()
average_increase_normal = gdf[gdf['Super_Spreader_Event'] == False]['Case_Increase'].mean()

print(f"Average Case Increase (Super-Spreader): {average_increase_super_spreader:.2f}")
print(f"Average Case Increase (Normal Spread): {average_increase_normal:.2f}")

if average_increase_super_spreader > average_increase_normal:
    print("Super-spreader events appear to have a significant impact on disease spread.")
else:
    print("Super-spreader events do not appear to have a significant impact on disease spread based on this data.")