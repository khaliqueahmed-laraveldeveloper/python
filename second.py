import folium
from folium.features import DivIcon
import webbrowser
import os
m = folium.Map(location=[31.5204, 64.3587], zoom_start=10)

folium.Marker(
    location=[45.5300, -122.6700],
    icon=DivIcon(
        icon_size=(150, 36),
        icon_anchor=(0, 0),
        # Inject custom HTML and inline CSS background style!
        html='<div style="font-size: 12pt; color: white; background-color: #8E44AD; padding: 5px; border-radius: 5px; text-align: center; font-weight: bold;">Custom Box BG</div>',
    ))
m.save("map.html")
webbrowser.open("file://" + os.path.realpath('map.html'))