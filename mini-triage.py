tickets = [
{"id": 101, "wait": 12, "premium": False},
{"id": 102, "wait": 3,  "premium": True},
{"id": 103, "wait": 2,  "premium": False},]

def triage(ticket):
    if ticket["wait"] > 10:
        return "High"
    elif ticket["premium"]:
        return "Medium"
    return "Low"

counts = {}
for t in tickets:
    level = triage(t)
    counts[level] = counts.get(level, 0) + 1
    print(f"Ticket {t['id']}: {level}")
print("Summary:", counts)