tasks = ["review", "test", "deploy"]

tasks.append("monitor")

tasks[1] = "run test"

agent = {"name" :"Ken", "calls": 40}

agent["calls"] += 1

print(tasks)

print(tasks[0], len(tasks))

print(agent["name"],agent["calls"])

print(agent.get("shift", "not assigned"))

