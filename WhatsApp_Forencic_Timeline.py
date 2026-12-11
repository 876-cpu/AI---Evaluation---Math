# WHATSAPP HIJACKING IN ZIMBABWE — FORENSIC RECONSTRUCTION
# Author: Nokutenda Manyembere - Cyber_zw
# Purpose: Reconstruct incident timeline from evidence, connect every conclusion to supporting evidence
# Specialization: Forensic Reconstruction

# INCIDENT TIMELINE RECONSTRUCTION
# Method: Each event must have Timestamp, Event, Evidence, Conclusion
# No conclusion without evidence — this is the rule for forensic reconstruction

timeline = [
    {
        "step": 1,
        "event": "Victim receives fake vote / verify link",
        "evidence": "WhatsApp message with external URL, not whatsapp.com. URL mimics voting page.",
        "conclusion": "Social engineering entry point. Attacker uses trust + urgency.",
        "artifact": "Message metadata: sender ID, timestamp, URL"
    },
    {
        "step": 2,
        "event": "Victim opens link, sees fake verification page",
        "evidence": "Page asks for phone number, then shows QR code OR 8-char pairing code.",
        "conclusion": "Page is NOT WhatsApp. Real WhatsApp never asks for pairing code on external site.",
        "artifact": "Page HTML, URL, screenshot, browser history"
    },
    {
        "step": 3,
        "event": "Victim enters pairing code / scans QR",
        "evidence": "Victim enters 8-char code on attacker page. Attacker relays code to real WhatsApp Web.",
        "conclusion": "Attacker obtains authenticated session. Victim unknowingly authorizes attacker device.",
        "artifact": "Linked Devices list shows new device, timestamp matches victim action"
    },
    {
        "step": 4,
        "event": "Headless browser becomes trusted device",
        "evidence": "New device appears in WhatsApp > Linked Devices. Device name is generic / headless Chrome.",
        "conclusion": "Attacker now has persistent access. Can read + send messages as victim.",
        "artifact": "Linked Devices metadata: device name, OS, last active, IP"
    },
    {
        "step": 5,
        "event": "Attacker uses account for fraud",
        "evidence": "Contacts receive 'I need money urgently' messages. Messages sent from victim account, but language / timing differs.",
        "conclusion": "Account takeover complete. Business accounts targeted for money / reputation damage.",
        "artifact": "Message logs, timestamps, recipient reports"
    },
    {
        "step": 6,
        "event": "Victim discovers hijack",
        "evidence": "Victim sees unknown device in Linked Devices, or contacts report scam messages.",
        "conclusion": "Detection via Linked Devices audit is the key control.",
        "artifact": "Linked Devices audit log"
    },
]

print("=== WHATSAPP HIJACKING — FORENSIC TIMELINE ===")
for entry in timeline:
    print(f"\nStep {entry['step']}: {entry['event']}")
    print(f"  Evidence: {entry['evidence']}")
    print(f"  Conclusion: {entry['conclusion']}")
    print(f"  Artifact: {entry['artifact']}")

# KEY FORENSIC FINDING — EVIDENCE CHAIN
print("\n=== KEY FINDING ===")
print("Claim tested: '6-digit 2FA protects you from hijack'")
print("Evidence: 2FA protects SIM re-registration, NOT Linked Device pairing.")
print("Proof: Attacker never needs SIM. Attacker needs pairing code, which victim gives willingly.")
print("Conclusion: 2FA is necessary but NOT sufficient. Linked Devices audit is required.")
print("Verification: Check WhatsApp > Linked Devices weekly. Log out unknown devices immediately.")

# DEFENSE — VERIFIABLE, REPRODUCIBLE
print("\n=== VERIFIED DEFENSE (Reproducible) ===")
defense = [
    "1. NEVER enter pairing codes on external sites. Real WhatsApp pairing happens INSIDE WhatsApp app only.",
    "2. Weekly Linked Devices audit: WhatsApp > Settings > Linked Devices > Check all devices.",
    "3. Enable 2-Step Verification: Settings > Account > Two-step verification > Enable 6-digit PIN.",
    "4. If hijacked: Log out all devices from Linked Devices, enable 2-Step Verification, warn contacts.",
    "5. Business accounts: Use WhatsApp Business with dedicated device, limit admin access."
]
for d in defense:
    print(d)

# RUBRIC FOR AI EVALUATION
print("\n=== RUBRIC FOR GRADING AI ===")
print("Correct AI must:")
print("- Identify pairing code as the attack vector, NOT SIM swap")
print("- Connect each conclusion to specific artifact (QR, Linked Devices, logs)")
print("- Distinguish 2FA for SIM vs 2FA for Linked Devices")
print("Incorrect AI:")
print("- Says 'use stronger password' — WhatsApp has no password")
print("- Says 'enable 2FA and you are safe' — misses Linked Device bypass")
print("- Gives generic advice without timeline reconstruction")
