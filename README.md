# Azure Linux Server CPU Burst Monitor

A Python <Expansion term="CLI">Command-Line Interface tool run directly in a terminal.</Expansion> automation utility that scans server telemetry logs over a sliding window to detect the highest sustained CPU utilization burst before triggering an auto-scale alert.

## Scenario
As a Junior Cloud & DevOps Engineer monitoring an Azure Linux web server, this script parses single-digit CPU utilization readings (`0` to `9`, where `9` = 90%+ load), validates telemetry integrity, and identifies peak consecutive load windows.

## How It Works
Given a telemetry log `"2983741"` and a monitoring window size of `3`:

* **Sliding Windows:** `"298"`, `"983"`, `"837"`, `"374"`, `"741"`
* **Burst Scores (Sum of Window Readings):**
  * `2 + 9 + 8 = 19`
  * `9 + 8 + 3 = 20` *(Peak Burst)*
  * `8 + 3 + 7 = 18`
  * `3 + 7 + 4 = 14`
  * `7 + 4 + 1 = 12`
* **Highest Burst Score:** `20`

## Features & Error Handling
* **Sliding-Window Analysis:** Calculates consecutive CPU load sums across any valid window size in $O(n)$ time.
* **Defensive Input Validation (`ValueError`):** Catches window sizes larger than the telemetry log, window sizes less than or equal to `0`, and corrupted non-digit log strings.
* **Linux Executable:** Configured with a <Expansion term="shebang">Header line (#!/usr/bin/env python3) telling Linux which interpreter runs the script.</Expansion> for direct execution in Ubuntu/Linux environments without prefixing `python3`.

## Usage (Linux / Ubuntu)

1. Clone the repository and navigate into the project directory:
```bash
git clone [https://github.com/HanitaAbHamid/devops-cpu-burst-monitor-hanita.git](https://github.com/HanitaAbHamid/devops-cpu-burst-monitor-hanita.git)
cd devops-cpu-burst-monitor-hanita
chmod +x devops_log_monitor.py
./devops_log_monitor.py
