# Vaigai Parcel Service (VPS) – Intelligent Parcel Management System

- **Student Name:** Raghul V
- **Register Number:** URK23CS1148
- **Department:** Computer Science and Engineering
- **College:** Karunya Institute of Technology and Sciences
- **Selected Role:** Software Programmer (`SoftwareProgrammer`)

## Project Description

Vaigai Parcel Service (VPS) is a Python command-line application built for managing daily courier bookings, parcel pricing and status workflows, shortest-route planning across central Tamil Nadu towns, and monthly business customer billing.

## Problem Statement

VPS receives messy daily booking exports (with extra spaces, missing weights, duplicate IDs, and invalid service names) and needs a reliable tool to validate bookings, compute charges, plan the shortest van routes, and generate accurate monthly invoices without crashing.

## Technologies Used

- **Language:** Python 3.12+ (standard library: `csv`, `json`, `argparse`, `heapq`, `math`, `time`, `random`, `os`, `sys`)
- **Testing:** `pytest`
- **CI/CD:** GitHub Actions (`.github/workflows/tests.yml`)
- **Version Control:** Git & GitHub

## Project Structure

```text
jrba-programmer-URK23CS1148/
├── algorithms.py              # Task 1: binary_search, merge_sort, find_duplicates, top_k_heaviest, build_graph, shortest_route
├── COMPLEXITY.md              # Task 1: Big-O time and space complexity table
├── bench.py                   # Task 1: 500-lookup timing benchmark (list vs binary_search vs set)
├── models.py                  # Task 2: Parcel hierarchy, InvalidStatusError, make_parcel, Hub
├── vps.py                     # Task 3: CSV loader and CLI (summary, export, route)
├── billing.py                 # Task 4: Monthly billing module (6 bugs fixed)
├── BUGS.md                    # Task 4: Root-cause table for all 6 billing bugs
├── data/
│   ├── roads.csv              # Inter-town road network distances
│   └── bookings.csv           # Sample daily bookings CSV (with deliberate errors)
├── tests/
│   └── test_vps.py            # Automated pytest suite
├── .github/workflows/
│   └── tests.yml              # GitHub Actions CI workflow
├── requirements.txt           # pytest
├── .gitignore
└── README.md
```

## Installation

```bash
git clone https://github.com/<username>/jrba-programmer-URK23CS1148.git
cd jrba-programmer-URK23CS1148
python -m venv .venv
.venv\Scripts\activate        # Windows (or: source .venv/bin/activate on Mac/Linux)
pip install -r requirements.txt
```

## Running Tests

```bash
python -m pytest -v
```

## CLI Commands

| Command | What it does | Exit codes |
| :--- | :--- | :--- |
| `python vps.py summary <bookings.csv>` | Loads bookings, skips blank lines, rejects invalid rows, and prints valid count, rejected count, total charge, and service breakdown (A–Z). | `0` on success; `1` if file not found |
| `python vps.py export <bookings.csv> <output.json>` | Validates bookings and writes `valid_count`, `rejected`, `total_charge`, and `parcels` to JSON (creating parent folders if needed). | `0` on success; `1` if file not found |
| `python vps.py route <from> <to> [--roads <file>]` | Computes the shortest van route and total km using Dijkstra's algorithm (defaults to `data/roads.csv`). | `0` on route found or no route; `1` if file not found or unknown town |

## Algorithm Overview

- **`binary_search`**: Manual $O(\log n)$ search on sorted lists without built-ins.
- **`merge_sort`**: Manual $O(n \log n)$ stable, non-mutating merge sort with optional `key`.
- **`find_duplicates`**: $O(n)$ duplicate detection using sets, returning sorted unique duplicates.
- **`top_k_heaviest`**: Ranks parcels heaviest-first (ties broken by smaller ID) and returns top `k`.
- **`shortest_route`**: Dijkstra's shortest path using `heapq` over an undirected weighted graph.

## AI Usage Log & Demo

- **AI Usage Log:** Maintained in Google Sheet `SP_URK23CS1148_AI_Log` (tab `AI_Log`).
- **Demo Video:** `SP_URK23CS1148_Demo` (MP4, max 3 minutes) in the submission Google Drive folder.
