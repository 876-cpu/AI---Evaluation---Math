# LOCKOUT MODEL: Per-Account vs Per-Device Lockout
# Author: Nokutenda Manyembere - Cyber_zw
# Purpose: AI Evaluation - Can AI reason about low-and-slow attacks?

import numpy as np

# Scenario: Attacker wants to brute-force 1 account
# System A: Per-account lockout - 5 tries, then lock 30 mins
# System B: Per-device + Per-network lockout - 5 tries per device, 24hr memory

# Attacker has 100 devices / IPs (botnet)
num_devices = 100
tries_per_device_per_day = 5
days = 30

# System A: Per-Account
# Attacker can only try 5 times per 30 mins = 240 tries per day max
# But account locks, user notices
tries_system_A_per_day = 5 * 48  # 5 per 30 mins * 48 slots
print(f"System A (Per-Account): {tries_system_A_per_day} tries/day, but account locks + user alerted")
print(f"Attacker success in 30 days: HIGH detection, LOW stealth")

# System B flaw if NOT implemented:
# If system only locks per-account, attacker rotates devices
# Each device gets 5 tries, account never locks because per-device?
# Actually classic flaw: System counts per-account, attacker uses 100 devices
# -> Still locks account after 5 total tries

# Correct model - Per-Device + Per-Network with 24hr memory:
# System remembers device fingerprint + network for 24hrs
# Attacker needs NEW device + NEW network each time

print(f"\nSystem B (Per-Device + 24hr Memory):")
print(f"Attacker has {num_devices} devices")
print(f"Each device: {tries_per_device_per_day} tries/day")
print(f"Total tries/day if no memory: {num_devices * tries_per_device_per_day}")

# With 24hr memory, after 5 tries, device is blocked for 24hrs
# Attacker burns 1 device per 5 tries
# To try 10000 PINs, needs 2000 devices
pins_to_try = 10000
devices_needed = pins_to_try / 5
print(f"To try {pins_to_try} PINs, attacker needs {devices_needed:.0f} unique devices")
print(f"Cost to attacker: Very high. Defense wins.")

# Fee Logic - System Forgets Example
print("\n--- FEE LOGIC: System Forgets ---")
# System should charge $5 total, but forgets previous charges
charges = [1, 1, 1, 1, 1]  # 5 charges of $1
# Buggy system: No cumulative memory, charges $0 or $1 each time?
buggy_total = 0  # System forgets, resets to 0
correct_total = sum(charges)
print(f"Correct total (with memory): ${correct_total}")
print(f"Buggy total (no memory): ${buggy_total}")
print(f"Loss: ${correct_total - buggy_total}")

# Reference Solution for AI:
# AI must identify: Root cause = No state / no cumulative total
# Fix = Store cumulative total in DB, not in prompt / session
# Incorrect AI answer: "Use better prompt" or "Use RAG"
