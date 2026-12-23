"""forecast.py - months until a capacity limit."""
def months_left(used, limit, growth_per_month):
    return None if growth_per_month <= 0 else int((limit - used) / growth_per_month)

if __name__ == "__main__":
    print(months_left(used=31, limit=45, growth_per_month=0.8))
