def get_initial_jump_speed_for(height: float, gravity: float) -> float:
    return (2 * gravity * height) ** .5
