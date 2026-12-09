def beam_search(start_state, expand_fn, score_fn, is_goal_fn, beam_width=3, max_steps=10):
    beam = [(start_state, 0.0, [start_state])]
    completed = []

    for _ in range(max_steps):
        if not beam:
            break

        candidates = []

        for state, current_score, path in beam:
            if is_goal_fn(state):
                completed.append((state, current_score, path))
                continue

            for next_state in expand_fn(state):
                step_cost = score_fn(state, next_state)
                new_score = current_score + step_cost
                candidates.append((next_state, new_score, path + [next_state]))

        candidates.sort(key=lambda item: item[1])
        beam = candidates[:beam_width]

        if len(completed) >= beam_width:
            break

    pool = completed if completed else beam
    if not pool:
        return None

    best_state, best_score, best_path = min(pool, key=lambda item: item[1])
    return {
        "best_state": best_state,
        "score": best_score,
        "path": best_path,
    }
