import json
import math
import random
import csv


def euclidean_distance(p1, p2):
    return math.sqrt((p2[0] - p1[0])**2 + (p2[1] - p1[1])**2)

with open("data.json", "r") as file:
    data = json.load(file)

warehouses = data["warehouses"]
agents = data["agents"]
packages = data["packages"]

report = {}
for agent in agents:
    report[agent] = {
        "packages_delivered": 0,
        "total_distance": 0.0
    }
# Bonus-3: New agent joins mid-day
agents["A4"] = [20, 20]
report["A4"] = {
    "packages_delivered": 0,
    "total_distance": 0.0
}

for package in packages:
    warehouse = package["warehouse"]
    warehouse_location = warehouses[warehouse]

    nearest_agent = None
    min_distance = float("inf")

    for agent, agent_location in agents.items():
        distance = euclidean_distance(agent_location, warehouse_location)
        if distance < min_distance:
            min_distance = distance
            nearest_agent = agent
            #Bonus-2:
            print(f"{nearest_agent} : Agent -> {warehouse} -> Destination")

    agent_location = agents[nearest_agent]
    destination = package["destination"]

    distance1 = euclidean_distance(agent_location, warehouse_location)
    distance2 = euclidean_distance(warehouse_location, destination)

    #total_distance = distance1 + distance2
    #Bonus-1:
    delay_factor = random.uniform(0.9, 1.2)
    total_distance = (distance1 + distance2) * delay_factor

    report[nearest_agent]["packages_delivered"] += 1
    report[nearest_agent]["total_distance"] += total_distance

best_agent = None
best_efficiency = float("inf")

for agent, stats in report.items():
    delivered = stats["packages_delivered"]

    if delivered > 0:
        efficiency = stats["total_distance"] / delivered
    else:
        efficiency = 0

    stats["total_distance"] = round(stats["total_distance"], 2)
    stats["efficiency"] = round(efficiency, 2)

    if delivered > 0 and efficiency < best_efficiency:
        best_efficiency = efficiency
        best_agent = agent

final_report = report
final_report["best_agent"] = best_agent

# Bonus-4:agent to CSV
with open("best_agent.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Agent", "Packages Delivered", "Efficiency"])
    writer.writerow([
        best_agent,
        report[best_agent]["packages_delivered"],
        report[best_agent]["efficiency"]
    ])


with open("report.json", "w") as file:
    json.dump(final_report, file, indent=4)

print("Program finished successfully!")
