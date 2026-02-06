# ACIT4420 Final Project – Problem Solving with Scripts

This repository contains my final project for **ACIT4420 – Problem Solving with Scripts** at Oslo Metropolitan University.

The project consists of **two modular Python applications**:

1. 🚚 Courier Route Optimizer (jawdatCourierOptimizer)
2. 🧬 Conway’s Game of Life Simulator (GameOfLife_JA)

The goal of the project was to demonstrate software engineering techniques such as modular design, testing, logging, CLI tools, decorators, and metaprogramming.

---

# Part 1 – Courier Route Optimizer

A modular Python tool that optimizes courier delivery routes in Oslo.

## Features
- Loads deliveries from CSV files
- Validates data and rejects invalid rows
- Calculates route using greedy urgency-based heuristic
- Supports transport modes:
  - Car
  - Bicycle
  - Walking
- Calculates:
  - Distance
  - Travel time
  - Cost
  - CO₂ emissions
- Generates outputs:
  - route.csv
  - metrics.csv
  - logs
  - route plots

## Concepts used
- Dataclasses
- Decorators (timing functions)
- Logging
- CLI application
- Haversine distance
- Automated testing (pytest)

---

# Part 2 – Conway’s Game of Life

A simulation of Conway’s Game of Life using modular Python design.

## Features
- Grid-based simulation
- Pattern loading from text files
- Multiple rule sets using decorator registry
- Simulation logging and snapshots
- Custom error handling

## Concepts used
- OOP design
- Decorators
- Custom exceptions
- CLI interface

---

# Technologies
- Python 3
- VS Code
- pytest
- matplotlib (optional)

---

# Author
Jawdat Androus  
Oslo Metropolitan University

