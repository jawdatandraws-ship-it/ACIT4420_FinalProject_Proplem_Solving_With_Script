# very simple data models
from dataclasses import dataclass
from .jawdat_meta import jawdat_add_to_dict_method

@jawdat_add_to_dict_method
@dataclass
class jawdat_Delivery:
    customer: str
    latitude: float
    longitude: float
    priority: str
    weight_kg: float

@jawdat_add_to_dict_method
@dataclass
class jawdat_Mode:
    name: str
    speed_kmh: float
    cost_per_km: float
    co2_g_per_km: float
