
def fcfs_scheduling(processes):

    # Sort processes according to arrival time
    processes = sorted(
        processes,
        key=lambda process: process["arrival"]
    )

    current_time = 0

    results = []
    gantt_chart = []

    total_waiting_time = 0
    total_turnaround_time = 0

    for process in processes:

        pid = process["pid"]
        arrival = process["arrival"]
        burst = process["burst"]

        # Check CPU idle time
        if current_time < arrival:

            gantt_chart.append({
                "process": "Idle",
                "start": current_time,
                "end": arrival
            })

            current_time = arrival

        # Calculate process execution
        start_time = current_time
        completion_time = start_time + burst

        turnaround_time = completion_time - arrival
        waiting_time = turnaround_time - burst

        # Store process results
        results.append({
            "pid": pid,
            "arrival": arrival,
            "burst": burst,
            "start": start_time,
            "completion": completion_time,
            "turnaround": turnaround_time,
            "waiting": waiting_time
        })

        # Store Gantt chart information
        gantt_chart.append({
            "process": pid,
            "start": start_time,
            "end": completion_time
        })

        total_waiting_time += waiting_time
        total_turnaround_time += turnaround_time

        current_time = completion_time

    # Calculate averages
    total_processes = len(processes)

    average_waiting_time = (
        total_waiting_time / total_processes
    )

    average_turnaround_time = (
        total_turnaround_time / total_processes
    )

    return {
        "results": results,
        "gantt_chart": gantt_chart,
        "average_waiting_time": average_waiting_time,
        "average_turnaround_time": average_turnaround_time
    }



if __name__ == "__main__":

    processes = [
        {"pid": "P1", "arrival": 0, "burst": 5},
        {"pid": "P2", "arrival": 1, "burst": 3},
        {"pid": "P3", "arrival": 2, "burst": 2}
    ]

    output = fcfs_scheduling(processes)

    print("\nFCFS CPU SCHEDULING")
    print("-" * 50)

    for process in output["results"]:

        print(
            f'{process["pid"]}: '
            f'CT={process["completion"]}, '
            f'TAT={process["turnaround"]}, '
            f'WT={process["waiting"]}'
        )

    print("\nAverage Waiting Time:",
          round(output["average_waiting_time"], 2))

    print("Average Turnaround Time:",
          round(output["average_turnaround_time"], 2))

    print("\nGantt Chart:")

    for item in output["gantt_chart"]:
        print(
            item["process"],
            item["start"],
            "to",
            item["end"]
        )
