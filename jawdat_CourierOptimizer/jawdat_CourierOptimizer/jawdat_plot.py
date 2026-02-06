# very simple plotting helper
from typing import List, Tuple
import matplotlib.pyplot as plt

def jawdat_plot_route(route_coords: List[Tuple[float, float]], out_path: str):
    # route_coords is [(lat, lon), ...] including depot at start and end
    lats = [lat for lat, _ in route_coords]
    lons = [lon for _, lon in route_coords]
    plt.figure()
    plt.plot(lons, lats, marker="o")  # simple line + points
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.title("jawdat route")
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()
