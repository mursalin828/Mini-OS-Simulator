
# ==========================================
# MEMORY MANAGEMENT ALGORITHMS
# First Fit and Best Fit
# ==========================================


def first_fit(memory_blocks, processes):
    """
    Allocate processes using First Fit algorithm.
    Selects the first available block large enough.
    """

    return allocate_memory(
        memory_blocks,
        processes,
        "First Fit"
    )


def best_fit(memory_blocks, processes):
    """
    Allocate processes using Best Fit algorithm.
    Selects the smallest available block that fits.
    """

    return allocate_memory(
        memory_blocks,
        processes,
        "Best Fit"
    )


def allocate_memory(memory_blocks, processes, algorithm):
    """
    Common memory allocation engine.

    memory_blocks:
        List of memory block sizes.

    processes:
        List of dictionaries:
        {"pid": "P1", "size": 100}
    """

    # Validate memory blocks
    if not memory_blocks:
        raise ValueError("At least one memory block is required.")

    if any(
        not isinstance(size, int) or isinstance(size, bool) or size <= 0
        for size in memory_blocks
    ):
        raise ValueError("Memory block sizes must be positive integers.")

    # Validate processes
    if not processes:
        raise ValueError("At least one process is required.")

    process_ids = set()

    for process in processes:

        if not isinstance(process, dict):
            raise ValueError("Invalid process data.")

        pid = process.get("pid")
        size = process.get("size")

        if not isinstance(pid, str) or not pid.strip():
            raise ValueError("Invalid process ID.")

        if pid.lower() in process_ids:
            raise ValueError("Duplicate process ID.")

        process_ids.add(pid.lower())

        if (
            not isinstance(size, int)
            or isinstance(size, bool)
            or size <= 0
        ):
            raise ValueError(
                f"Invalid memory requirement for {pid}."
            )

    # Copy data to avoid modifying original input
    blocks = [
        {
            "block_id": f"B{i + 1}",
            "size": size,
            "available": True
        }
        for i, size in enumerate(memory_blocks)
    ]

    allocations = []

    # Process allocation
    for process in processes:

        pid = process["pid"]
        process_size = process["size"]

        selected_index = None

        # FIRST FIT
        if algorithm == "First Fit":

            for index, block in enumerate(blocks):

                if (
                    block["available"]
                    and block["size"] >= process_size
                ):

                    selected_index = index
                    break

        # BEST FIT
        elif algorithm == "Best Fit":

            suitable_blocks = [
                (index, block["size"])
                for index, block in enumerate(blocks)
                if (
                    block["available"]
                    and block["size"] >= process_size
                )
            ]

            if suitable_blocks:

                selected_index = min(
                    suitable_blocks,
                    key=lambda item: item[1]
                )[0]

        else:

            raise ValueError("Unsupported allocation algorithm.")

        # Allocation successful
        if selected_index is not None:

            block = blocks[selected_index]

            block["available"] = False

            internal_fragmentation = (
                block["size"] - process_size
            )

            allocations.append({
                "pid": pid,
                "block_id": block["block_id"],
                "block_size": block["size"],
                "process_size": process_size,
                "fragmentation": internal_fragmentation,
                "status": "Allocated"
            })

        # Allocation failed
        else:

            allocations.append({
                "pid": pid,
                "block_id": "--",
                "block_size": 0,
                "process_size": process_size,
                "fragmentation": 0,
                "status": "Not Allocated"
            })

    # Calculate statistics
    total_memory = sum(memory_blocks)

    allocated_memory = sum(
        item["process_size"]
        for item in allocations
        if item["status"] == "Allocated"
    )

    internal_fragmentation = sum(
        item["fragmentation"]
        for item in allocations
    )

    free_memory = sum(
        block["size"]
        for block in blocks
        if block["available"]
    )

    allocated_blocks = sum(
        1 for block in blocks
        if not block["available"]
    )

    free_blocks = sum(
        1 for block in blocks
        if block["available"]
    )

    return {
        "algorithm": algorithm,
        "allocations": allocations,
        "blocks": blocks,
        "total_memory": total_memory,
        "allocated_memory": allocated_memory,
        "free_memory": free_memory,
        "internal_fragmentation": internal_fragmentation,
        "allocated_blocks": allocated_blocks,
        "free_blocks": free_blocks,
        "successful_allocations": sum(
            1 for item in allocations
            if item["status"] == "Allocated"
        ),
        "failed_allocations": sum(
            1 for item in allocations
            if item["status"] == "Not Allocated"
        )
    }
