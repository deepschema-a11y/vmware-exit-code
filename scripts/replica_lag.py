"""replica_lag.py - replicas older than the target."""
def late(replicas, target_minutes):
    return [r["vm"] for r in replicas if r["age_minutes"] > target_minutes or r["failed"]]

if __name__ == "__main__":
    print(late([{"vm": 101, "age_minutes": 12, "failed": 0},
                {"vm": 102, "age_minutes": 95, "failed": 3}], 30))
