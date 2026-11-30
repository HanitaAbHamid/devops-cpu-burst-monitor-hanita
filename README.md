# Azure Linux Server CPU Burst Monitor

A Python CLI automation tool that scans server telemetry logs over a sliding window to detect the highest sustained CPU utilization burst before triggering an auto-scale alert.

## Scenario
As a Junior Cloud & DevOps Engineer monitoring an Azure Linux web server, this script parses single-digit CPU utilization readings (`0` to `9`, where `9` = 90%+ load), validates telemetry integrity, and identifies peak consecutive load windows.

## How It Works
Given a telemetry log `"2983741"` and a monitoring window size of `3`:
* **Sliding Windows:** `"298"`, `"983"`, `"837"`, `"374"`, `"741"`
* **Burst Scores:**
  * `2 + 9 + 8 = 19`
  * `9 + 8 + 3 = 20`
  * `8 + 3 + 7 = 18`
  * `3 + 7 + 4 = 14`
  * `7 + 4 + 1 = 12`
* **Highest Burst Score:** `20`

## Features & Error Handling
* **Sliding Window Analysis:** Calculates consecutive CPU load sums across any valid window size.
* **Input Validation (`ValueError`):** Catches window sizes larger than the log, window sizes `<= 0`, and corrupted non-digit telemetry strings.
* **Linux Executable:** Configured with `#!/usr/bin/env python3` for direct execution in Ubuntu/Linux environments.

## Usage (Linux / Ubuntu)

```bash
chmod +x devops_log_monitor_hanita.py
./devops_log_monitor_hanita.py