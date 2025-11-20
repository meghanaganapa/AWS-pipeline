import csv, json, random, datetime

# ---- customers.csv ----
with open("customers.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["customer_id", "first_name", "last_name", "email", "signup_date", "country"])
    for cid in range(1, 21):
        writer.writerow([
            cid,
            f"First{cid}",
            f"Last{cid}",
            f"user{cid}@example.com",
            f"2024-0{random.randint(1,9)}-{random.randint(10,28)}",
            random.choice(["AU", "NZ", "SG"])
        ])

# ---- orders.csv ----
with open("orders.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["order_id", "customer_id", "order_date", "status", "amount"])
    oid = 1
    for cid in range(1, 21):
        for _ in range(random.randint(1, 5)):
            writer.writerow([
                oid,
                cid,
                f"2024-{random.randint(1,12):02d}-{random.randint(1,28):02d}",
                random.choice(["NEW", "SHIPPED", "CANCELLED"]),
                round(random.uniform(10, 500), 2)
            ])
            oid += 1

# ---- events.json (one JSON object per line) ----
events = []
for eid in range(1, 51):
    events.append({
        "event_id": eid,
        "customer_id": random.randint(1, 20),
        "event_type": random.choice(["VIEW", "ADD_TO_CART", "CHECKOUT"]),
        "event_ts": datetime.datetime(2024, random.randint(1, 12), random.randint(1, 28), random.randint(0, 23), random.randint(0, 59)).isoformat()
    })

with open("events.json", "w") as f:
    for e in events:
        f.write(json.dumps(e) + "\n")
