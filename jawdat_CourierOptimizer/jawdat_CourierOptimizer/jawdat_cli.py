# very simple CLI
import argparse, logging
from pathlib import Path
from .jawdat_logging import jawdat_setup_logging
from .jawdat_utils import jawdat_load_deliveries
from .jawdat_optimizer import jawdat_modes_registry, jawdat_optimize_route
from .jawdat_plot import jawdat_plot_route

def jawdat_main_cli():
    # parse args and run
    p = argparse.ArgumentParser(prog="jawdat_courier", description="Simple courier optimizer")
    p.add_argument("--input", required=True, help="path to deliveries.csv")
    p.add_argument("--depot-lat", required=True, type=float, help="depot latitude")
    p.add_argument("--depot-lon", required=True, type=float, help="depot longitude")
    p.add_argument("--mode", choices=["car","bicycle","walking"], default="car", help="transport mode")
    p.add_argument("--objective", choices=["time","cost","co2"], default="time", help="objective")
    p.add_argument("--outdir", default="outputs", help="output directory")
    p.add_argument("--log", default="run.log", help="log file name")
    p.add_argument("--metrics", default=None, help="optional metrics csv name")
    p.add_argument("--plot", action="store_true", help="save a simple route plot to the output directory")
    args = p.parse_args()

    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    log_path = outdir / args.log
    logger = jawdat_setup_logging(str(log_path))

    rejected_path = outdir / "rejected.csv"
    deliveries = jawdat_load_deliveries(args.input, str(rejected_path))
    logger.info({"event":"rows_loaded","valid":len(deliveries)})

    modes = jawdat_modes_registry()
    mode = modes[args.mode]

    route_path = outdir / "route.csv"
    metrics_path = (outdir / args.metrics) if args.metrics else None

    summary = jawdat_optimize_route(
        depot_lat=args.depot_lat, depot_lon=args.depot_lon, deliveries=deliveries,
        mode=mode, objective=args.objective, output_route_path=str(route_path),
        metrics_path=str(metrics_path) if metrics_path else None
    )

    print("""
==== jawdat summary ====
Mode: {mode}
Objective: {obj}
Total distance (km): {km:.2f}
Total time (h): {h:.2f}
Total cost (NOK): {cost:.2f}
Total CO2 (g): {co2:.2f}
Outputs: {route_path}
Log: {log_path}
""".format(mode=mode.name, obj=args.objective, km=summary["total_km"], h=summary["total_h"],
             cost=summary["total_cost"], co2=summary["total_co2"], route_path=route_path, log_path=log_path))

    if args.plot:
        out_png = outdir / "route_plot.png"
        jawdat_plot_route(summary["route_coords"], str(out_png))
        print(f"Saved plot: {out_png}")
