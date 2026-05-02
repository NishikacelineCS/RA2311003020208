def select_tasks(tasks, max_time):
    selected_tasks = []
    used_time = 0
    total_impact = 0
    for i in range(len(tasks)):
        t = tasks[i]
        print("checking", t) 
        if used_time + t["Duration"] <= max_time:
            selected_tasks.append(t)
            used_time += t["Duration"]
            total_impact += t["Impact"]
    return {
        "tasks": selected_tasks,
        "time": used_time,
        "impact": total_impact
    }