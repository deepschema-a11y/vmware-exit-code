"""burndown.py - will the estate be moved in time."""
def projected(remaining, moved_per_week, weeks_left):
    if moved_per_week <= 0:
        return False, None
    need = remaining / moved_per_week
    return need <= weeks_left, round(need, 1)

if __name__ == "__main__":
    print(projected(190, 14, 20), projected(190, 6, 20))
