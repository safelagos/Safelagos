# SafeLagos AI: 3 reports in same area + same type = CONFIRMED
# This stops fake reports

reports = []

def add_report(report_type, area, voice_text=""):
    reports.append({"type": report_type, "area": area.lower(), "voice": voice_text})
    return check_verified(report_type, area)

def check_verified(report_type, area):
    area = area.lower()
    count = 0
    for r in reports:
        if r["type"] == report_type and r["area"] == area:
            count += 1
    if count >= 3:
        return f"CONFIRMED: {report_type} for {area} - {count} people don report am. Send alert!"
    else:
        return f"UNVERIFIED: {report_type} for {area} - only {count} report(s). Need 3 to confirm."

# Example test:
# print(add_report("Flood", "Ikeja"))
# print(add_report("Flood", "Ikeja"))
# print(add_report("Flood", "Ikeja"))
