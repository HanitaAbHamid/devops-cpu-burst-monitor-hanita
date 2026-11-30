#!/usr/bin/env python3

def max_cpu_burst(telemetry_log, window_size):
    # Bonus Task A: Error handling
    if window_size > ______(telemetry_log):
        raise ValueError("Window size cannot exceed the telemetry log length.")
    if window_size <= 0:
        raise ValueError("Window size must be greater than zero.")
    if not telemetry_log.________():
        raise ValueError("Corrupted telemetry log: digits only.")

    highest_burst = 0

    # Slide the window across the telemetry log
    for i in range(len(telemetry_log) - window_size + 1):
        current_burst = 0

        # Add up the CPU digits inside the current window
        for reading in telemetry_log[i:________]:
            current_burst += ______(reading)

        if current_burst > ________:
            highest_burst = current_burst

    return highest_burst


# Bonus Task B: Interactive DevOps CLI
if __name__ == "__main__":
    try:
        log_input = ________("Paste CPU telemetry log: ")
        size_input = int(________("Enter monitoring window size (minutes): "))
        print("Highest CPU burst score:", max_cpu_burst(log_input, size_input))
    except ValueError as error:
        print("Alert Parser Error:", error)