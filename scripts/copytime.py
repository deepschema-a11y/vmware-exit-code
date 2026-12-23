"""copytime.py - hours to copy."""
def hours(tb, mb_per_s):
    return round(tb * 1024 * 1024 / mb_per_s / 3600, 1)

if __name__ == "__main__":
    for tb in (1, 4, 10):
        print(tb, hours(tb, 200), hours(tb, 500))
