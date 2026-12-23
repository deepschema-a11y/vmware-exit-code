"""shrink.py - hosts needed after retiring machines."""
from math import ceil

def after(total_mem_gb, retired_gb, gb_per_host, target=0.75, spare=1):
    return ceil((total_mem_gb - retired_gb) / (gb_per_host * target)) + spare

if __name__ == "__main__":
    print(after(4200, 0, 768), after(4200, 900, 768))
