# very simple greedy optimizer
from typing import List, Tuple, Dict
import csv, logging, math
from .jawdat_utils import jawdat_haversine
from .jawdat_models import jawdat_Delivery, jawdat_Mode
from .jawdat_decorators import jawdat_timing

# urgency multipliers
JAWDAT_PRIORITY_MULT = {"High": 0.6, "Medium": 1.0, "Low": 1.2}

def jawdat_modes_registry() -> Dict[str, jawdat_Mode]:
    # create mode registry
    return {
        "car": jawdat_Mode("Car", 50, 4, 120),
        "bicycle": jawdat_Mode("Bicycle", 15, 0, 0),
        "walking": jawdat_Mode("Walking", 5, 0, 0),
    }

def jawdat_estimate_time_hours(distance_km: float, mode: jawdat_Mode) -> float:
    # simple time in hours
    if mode.speed_kmh <= 0:
        return math.inf
    return distance_km / mode.speed_kmh

def jawdat_objective_cost(distance_km: float, mode: jawdat_Mode) -> float:
    # simple cost
    return distance_km * mode.cost_per_km

def jawdat_objective_co2(distance_km: float, mode: jawdat_Mode) -> float:
    # simple co2
    return distance_km * mode.co2_g_per_km

@jawdat_timing
def jawdat_optimize_route(depot_lat: float, depot_lon: float, deliveries: List[jawdat_Delivery], 
                          mode: jawdat_Mode, objective: str, output_route_path: str, metrics_path: str=None):
    # greedy nearest with urgency weight
    logger = logging.getLogger("jawdat_logger")
    remaining = deliveries.copy()
    current_lat, current_lon = depot_lat, depot_lon
    order = []
    total_distance = 0.0
    total_time_h = 0.0
    total_cost = 0.0
    total_co2 = 0.0
    metrics = []
    route_coords = [(depot_lat, depot_lon)]  # start with depot

    def score(idx, delivery, position_index):
        d = jawdat_haversine(current_lat, current_lon, delivery.latitude, delivery.longitude)
        urgency = JAWDAT_PRIORITY_MULT.get(delivery.priority, 1.0)
        position_penalty = (1 + 0.05 * position_index)
        weighted_d = d * urgency * position_penalty
        if objective == "time":
            return jawdat_estimate_time_hours(weighted_d, mode)
        elif objective == "cost":
            return jawdat_objective_cost(weighted_d, mode)
        else:
            return jawdat_objective_co2(weighted_d, mode)

    step = 0
    while remaining:
        scored = [(i, score(i, d, step)) for i, d in enumerate(remaining)]
        best_i, _ = min(scored, key=lambda x: x[1])
        best = remaining.pop(best_i)
        leg_km = jawdat_haversine(current_lat, current_lon, best.latitude, best.longitude)
        total_distance += leg_km
        total_time_h += jawdat_estimate_time_hours(leg_km, mode)
        total_cost += jawdat_objective_cost(leg_km, mode)
        total_co2 += jawdat_objective_co2(leg_km, mode)
        order.append((best, leg_km, total_distance, total_time_h, total_cost, total_co2))
        metrics.append({"step": step, "chosen_customer": best.customer, "leg_km": leg_km, "cum_km": total_distance})
        current_lat, current_lon = best.latitude, best.longitude
        route_coords.append((current_lat, current_lon))
        step += 1

    # return to depot
    back_km = jawdat_haversine(current_lat, current_lon, depot_lat, depot_lon)
    total_distance += back_km
    total_time_h += jawdat_estimate_time_hours(back_km, mode)
    total_cost += jawdat_objective_cost(back_km, mode)
    total_co2 += jawdat_objective_co2(back_km, mode)
    metrics.append({"step": step, "chosen_customer": "RETURN_DEPOT", "leg_km": back_km, "cum_km": total_distance})
    route_coords.append((depot_lat, depot_lon))

    # write route with lat/lon columns
    with open(output_route_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["stop_index","customer","latitude","longitude","leg_km","cum_km","eta_h","cost_nok","co2_g"])
        eta_cum = 0.0
        for i, (d, leg, cum, t, c, co2) in enumerate(order, start=1):
            eta_cum += (leg / mode.speed_kmh) if mode.speed_kmh > 0 else float("inf")
            writer.writerow([i, d.customer, round(d.latitude,6), round(d.longitude,6),
                             round(leg,3), round(cum,3), round(eta_cum,3), round(c,2), round(co2,2)])
        eta_cum += (back_km / mode.speed_kmh) if mode.speed_kmh > 0 else float("inf")
        writer.writerow([len(order)+1, "RETURN_DEPOT", round(depot_lat,6), round(depot_lon,6),
                         round(back_km,3), round(total_distance,3), round(eta_cum,3),
                         round(total_cost,2), round(total_co2,2)])

    if metrics_path:
        with open(metrics_path, "w", newline="", encoding="utf-8") as m:
            from csv import DictWriter
            w = DictWriter(m, fieldnames=["step","chosen_customer","leg_km","cum_km"])
            w.writeheader()
            w.writerows(metrics)

    logger.info({"event":"optimization_done","total_km":total_distance,"total_h":total_time_h,"total_cost":total_cost,"total_co2":total_co2})
    return {
        "total_km": total_distance,
        "total_h": total_time_h,
        "total_cost": total_cost,
        "total_co2": total_co2,
        "stops": len(order),
        "route_coords": route_coords
    }
