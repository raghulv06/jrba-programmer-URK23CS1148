"""Command-line tool and CSV booking loader for Vaigai Parcel Service."""

import argparse
import csv
import json
import os
import sys

from algorithms import build_graph, shortest_route
from models import Hub, make_parcel


# AI-assisted (Antigravity), checked by me.
def load_bookings(path):
    """Load bookings CSV into a Hub and a list of rejected row dicts."""
    hub = Hub("Tiruchirappalli")
    rejected = []

    with open(path, mode="r", encoding="utf-8", newline="") as handle:
        reader = csv.reader(handle)
        for line_num, row in enumerate(reader, start=1):
            if line_num == 1:
                continue
            if not row or all(cell.strip() == "" for cell in row):
                continue

            cleaned = [cell.strip() for cell in row]
            if len(cleaned) != 5:
                rejected.append(
                    {"line": line_num, "reason": f"Expected 5 fields, got {len(cleaned)}"}
                )
                continue

            parcel_id, sender, destination, weight_str, service = cleaned
            try:
                weight_kg = float(weight_str)
            except ValueError:
                rejected.append(
                    {"line": line_num, "reason": f"Invalid weight: {weight_str}"}
                )
                continue

            try:
                parcel = make_parcel(parcel_id, sender, destination, weight_kg, service)
                hub.add(parcel)
            except ValueError as exc:
                rejected.append({"line": line_num, "reason": str(exc)})

    return hub, rejected


def _cmd_summary(args):
    hub, rejected = load_bookings(args.bookings)
    counts = {"express": 0, "fragile": 0, "standard": 0}
    for parcel in hub:
        counts[parcel.service] = counts.get(parcel.service, 0) + 1

    service_parts = ", ".join(f"{name}={counts[name]}" for name in sorted(counts))
    print(f"Valid bookings: {len(hub)}")
    print(f"Rejected rows: {len(rejected)}")
    print(f"Total charge: Rs {hub.total_revenue()}")
    print(f"By service: {service_parts}")
    return 0


def _cmd_export(args):
    hub, rejected = load_bookings(args.bookings)
    output_dir = os.path.dirname(args.output)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    payload = {
        "valid_count": len(hub),
        "rejected": rejected,
        "total_charge": hub.total_revenue(),
        "parcels": [parcel.to_dict() for parcel in hub],
    }
    with open(args.output, mode="w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2)

    print(f"Wrote {args.output} ({len(hub)} parcels)")
    return 0


def _cmd_route(args):
    with open(args.roads, mode="r", encoding="utf-8", newline="") as handle:
        rows = [
            (row["from"].strip(), row["to"].strip(), int(row["km"].strip()))
            for row in csv.DictReader(handle)
        ]

    graph = build_graph(rows)
    distance, path = shortest_route(graph, args.start, args.end)
    if distance is None:
        print(f"No route from {args.start} to {args.end}")
    else:
        print(f"{' -> '.join(path)} ({distance} km)")
    return 0


def build_parser():
    """Create the CLI argument parser for vps.py."""
    parser = argparse.ArgumentParser(description="Vaigai Parcel Service CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    summary_parser = subparsers.add_parser("summary", help="Show booking summary")
    summary_parser.add_argument("bookings", help="Path to bookings CSV file")

    export_parser = subparsers.add_parser("export", help="Export valid bookings to JSON")
    export_parser.add_argument("bookings", help="Path to bookings CSV file")
    export_parser.add_argument("output", help="Path to output JSON file")

    route_parser = subparsers.add_parser("route", help="Find shortest route between towns")
    route_parser.add_argument("start", help="Origin town")
    route_parser.add_argument("end", help="Destination town")
    route_parser.add_argument(
        "--roads", default="data/roads.csv", help="Path to roads CSV file"
    )

    return parser


def main(argv=None):
    """Run the VPS CLI and return an integer exit code."""
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        if args.command == "summary":
            return _cmd_summary(args)
        if args.command == "export":
            return _cmd_export(args)
        if args.command == "route":
            return _cmd_route(args)
    except FileNotFoundError as exc:
        missing = exc.filename or getattr(args, "bookings", None) or getattr(args, "roads", "")
        print(f"Error: file not found: {missing}", file=sys.stderr)
        return 1
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    return 1


if __name__ == "__main__":
    sys.exit(main())
