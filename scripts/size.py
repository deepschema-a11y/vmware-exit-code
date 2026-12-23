"""size.py - hosts needed with one host able to fail."""
from math import ceil

def hosts_needed(cpu_cores_p95, mem_gb, cores_per_host, gb_per_host,
                 cpu_target=0.7, mem_target=0.8, spare=1):
    by_cpu = cpu_cores_p95 / (cores_per_host * cpu_target)
    by_mem = mem_gb / (gb_per_host * mem_target)
    return ceil(max(by_cpu, by_mem)) + spare

if __name__ == "__main__":
    print(hosts_needed(cpu_cores_p95=190, mem_gb=2900, cores_per_host=48, gb_per_host=768))
