def validate_input(reference_string, frame_count):

    if not isinstance(frame_count, int) or frame_count <= 0:
        raise ValueError("Number of frames must be greater than 0.")

    if not reference_string:
        raise ValueError("Reference string cannot be empty.")

    for page in reference_string:

        if not isinstance(page, int) or page < 0:
            raise ValueError(
                "Reference string must contain non-negative integers."
            )


# ==========================================
# COMMON RESULT FORMAT
# ==========================================

def create_step(page, frames, status, replaced_page,
                page_faults, page_hits):

    return {
        "page": page,
        "frames": frames.copy(),
        "status": status,
        "replaced_page": replaced_page,
        "page_faults": page_faults,
        "page_hits": page_hits
    }


# ==========================================
# FIFO PAGE REPLACEMENT
# ==========================================

def fifo_page_replacement(reference_string, frame_count):

    validate_input(reference_string, frame_count)

    frames = [None] * frame_count

    pointer = 0

    page_faults = 0
    page_hits = 0

    steps = []

    for page in reference_string:

        replaced_page = None

        # Check whether page already exists
        if page in frames:

            page_hits += 1

            status = "Hit"

        else:

            page_faults += 1

            status = "Fault"

            # Find an empty frame first
            if None in frames:

                empty_index = frames.index(None)

                frames[empty_index] = page

            else:

                # Replace the oldest page
                replaced_page = frames[pointer]

                frames[pointer] = page

                pointer = (pointer + 1) % frame_count

        steps.append(
            create_step(
                page,
                frames,
                status,
                replaced_page,
                page_faults,
                page_hits
            )
        )

    return build_output(
        "FIFO",
        reference_string,
        frame_count,
        steps,
        page_faults,
        page_hits
    )


# ==========================================
# LRU PAGE REPLACEMENT
# ==========================================

def lru_page_replacement(reference_string, frame_count):

    validate_input(reference_string, frame_count)

    frames = [None] * frame_count

    last_used = {}

    page_faults = 0
    page_hits = 0

    steps = []

    for current_time, page in enumerate(reference_string):

        replaced_page = None

        if page in frames:

            page_hits += 1

            status = "Hit"

        else:

            page_faults += 1

            status = "Fault"

            # Find an empty frame
            if None in frames:

                empty_index = frames.index(None)

                frames[empty_index] = page

            else:

                # Find the least recently used page
                lru_page = min(
                    frames,
                    key=lambda p: last_used[p]
                )

                replaced_page = lru_page

                replace_index = frames.index(lru_page)

                frames[replace_index] = page

        # Update last used time
        last_used[page] = current_time

        steps.append(
            create_step(
                page,
                frames,
                status,
                replaced_page,
                page_faults,
                page_hits
            )
        )

    return build_output(
        "LRU",
        reference_string,
        frame_count,
        steps,
        page_faults,
        page_hits
    )


# ==========================================
# OPTIMAL PAGE REPLACEMENT
# ==========================================

def optimal_page_replacement(reference_string, frame_count):

    validate_input(reference_string, frame_count)

    frames = [None] * frame_count

    page_faults = 0
    page_hits = 0

    steps = []

    for current_index, page in enumerate(reference_string):

        replaced_page = None

        if page in frames:

            page_hits += 1

            status = "Hit"

        else:

            page_faults += 1

            status = "Fault"

            # Use an empty frame if available
            if None in frames:

                empty_index = frames.index(None)

                frames[empty_index] = page

            else:

                # Find the page that will be used farthest
                future_pages = reference_string[
                    current_index + 1:
                ]

                next_uses = []

                for frame_page in frames:

                    if frame_page in future_pages:

                        next_uses.append(
                            future_pages.index(frame_page)
                        )

                    else:

                        # Page will never be used again
                        next_uses.append(float("inf"))

                replace_index = next_uses.index(
                    max(next_uses)
                )

                replaced_page = frames[replace_index]

                frames[replace_index] = page

        steps.append(
            create_step(
                page,
                frames,
                status,
                replaced_page,
                page_faults,
                page_hits
            )
        )

    return build_output(
        "Optimal",
        reference_string,
        frame_count,
        steps,
        page_faults,
        page_hits
    )


# ==========================================
# COMMON OUTPUT GENERATOR
# ==========================================

def build_output(
    algorithm,
    reference_string,
    frame_count,
    steps,
    page_faults,
    page_hits
):

    total_pages = len(reference_string)

    hit_ratio = (page_hits / total_pages) * 100

    fault_ratio = (page_faults / total_pages) * 100

    return {
        "algorithm": algorithm,
        "reference_string": reference_string.copy(),
        "frame_count": frame_count,
        "total_pages": total_pages,
        "page_faults": page_faults,
        "page_hits": page_hits,
        "hit_ratio": hit_ratio,
        "fault_ratio": fault_ratio,
        "steps": steps
    }


# ==========================================
# MAIN SIMULATION FUNCTION
# ==========================================

def simulate_page_replacement(
    reference_string,
    frame_count,
    algorithm
):

    algorithms = {
        "FIFO": fifo_page_replacement,
        "LRU": lru_page_replacement,
        "OPTIMAL": optimal_page_replacement
    }

    algorithm = algorithm.strip().upper()

    if algorithm not in algorithms:

        raise ValueError("Invalid page replacement algorithm.")

    return algorithms[algorithm](
        reference_string,
        frame_count
    )
