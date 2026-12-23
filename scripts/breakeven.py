"""breakeven.py - months until the move has paid for itself."""
def months(one_off, stay_per_year, new_per_year):
    saving = (stay_per_year - new_per_year) / 12
    return None if saving <= 0 else round(one_off / saving, 1)

if __name__ == "__main__":
    print(months(208000, 96000, 27000), months(208000, 40000, 45000))
